"""
Production-ready REST API for generating SEO-optimized product descriptions
using vision and text models.
"""

import logging
import os
from typing import Optional, Dict, Any
from datetime import datetime
import json
import base64
from io import BytesIO
import time

# ⚡ ВАЖНО: Устанавливаем использование только GPU 1 (NVIDIA H200)
# Это должно быть ДО импорта других библиотек, использующих CUDA
os.environ["CUDA_VISIBLE_DEVICES"] = "0"

import torch
from fastapi import FastAPI, File, UploadFile, Form, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, validator
import uvicorn
from PIL import Image
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    AutoProcessor,
    AutoModelForImageTextToText
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ============================================================================
# Model Loading
# ============================================================================

# Пути к локальным моделям и процессорам / токенизаторам (в директории проекта)
VIBE_MODEL_DIR = "./vibe/models"
VIBE_TOKENIZER_DIR = "./vibe/tokenizers"
VISION_SNAPSHOT_DIR = "./vision/models/models--AvitoTech--avision/snapshots/def8375a2aa67643348ffd93143691410576663f"

# Global variables for models
tokenizer_avibe = None
model_avibe = None
processor_avision = None
model_avision = None

# Initialize FastAPI app
app = FastAPI(
    title="Product SEO Description API",
    description="API for generating SEO-optimized product descriptions from images and properties",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================================
# Pydantic Models for Request/Response Validation
# ============================================================================

class ProductProperties(BaseModel):
    """Model for product properties"""
    name: Optional[str] = Field(None, description="Product name")
    color: Optional[str] = Field(None, description="Product color")
    material: Optional[str] = Field(None, description="Product material")
    brand: Optional[str] = Field(None, description="Product brand")
    size: Optional[str] = Field(None, description="Product size")
    category: Optional[str] = Field(None, description="Product category")
    price: Optional[float] = Field(None, description="Product price")
    additional_info: Optional[Dict[str, Any]] = Field(None, description="Additional properties")
    
    class Config:
        schema_extra = {
            "example": {
                "name": "Leather Jacket",
                "color": "Black",
                "material": "Genuine Leather",
                "brand": "Premium Brand",
                "size": "L",
                "category": "Outerwear",
                "price": 299.99,
                "additional_info": {
                    "season": "Winter",
                    "style": "Classic"
                }
            }
        }


class SEODescriptionResponse(BaseModel):
    """Response model for SEO description generation"""
    success: bool = Field(..., description="Whether the operation was successful")
    image_description: str = Field(..., description="Description generated from the image")
    final_description: str = Field(..., description="Final SEO-optimized description")
    metadata: Dict[str, Any] = Field(..., description="Additional metadata")
    
    class Config:
        schema_extra = {
            "example": {
                "success": True,
                "image_description": "A stylish black leather jacket with silver zippers...",
                "final_description": "Premium Black Leather Jacket - Classic Style...",
                "metadata": {
                    "processing_time": 2.5,
                    "timestamp": "2025-11-06T10:30:00"
                }
            }
        }


class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    timestamp: str
    version: str


# ============================================================================
# Model Integration Functions
# ============================================================================

async def process_image_with_vision_model(image_data: bytes, properties: ProductProperties) -> str:
    """
    Process image with vision-language model (Avision) to generate description.
    
    Args:
        image_data: Raw image bytes
        properties: Product properties for context
        
    Returns:
        Text description of the image
    """
    try:
        logger.info("Processing image with Avision model")
        gen_start = time.time()
        
        # Validate and load image
        try:
            image = Image.open(BytesIO(image_data)).convert("RGB")
            logger.info(f"Image loaded: {image.size}, format: {image.format}")
        except Exception as e:
            raise ValueError(f"Invalid image format: {str(e)}")
        
        # Prepare prompt with context from properties
        prompt_parts = ["Опиши это изображение товара подробно."]
        
        if properties.category:
            prompt_parts.append(f"Категория: {properties.category}.")
        if properties.name:
            prompt_parts.append(f"Название: {properties.name}.")
        if properties.brand:
            prompt_parts.append(f"Бренд: {properties.brand}.")
        if properties.color:
            prompt_parts.append(f"Цвет: {properties.color}.")
        if properties.material:
            prompt_parts.append(f"Материал: {properties.material}.")
            
        prompt_parts.append("Опиши внешний вид, качество, особенности и детали товара.")
        prompt = " ".join(prompt_parts)
        
        logger.info(f"Vision prompt: {prompt[:100]}...")
        
        # Create messages structure for chat template
        messages = [
            {
                "role": "user",
                "content": [
                    {"type": "image", "image": image},
                    {"type": "text", "text": prompt}
                ],
            }
        ]
        
        # Apply chat template
        chat_text = processor_avision.apply_chat_template(
            messages, 
            tokenize=False, 
            add_generation_prompt=True
        )
        
        # Process with processor
        inputs = processor_avision(
            text=[chat_text],
            images=image,
            return_tensors="pt",
            padding=True
        ).to(model_avision.device)
        
        logger.info(f"Input tokens: {inputs.input_ids.shape[1]}")
        
        # Generate description
        generated_ids = model_avision.generate(
            **inputs,
            max_new_tokens=200,
            do_sample=True,
            temperature=0.7,
            top_p=0.9,
            repetition_penalty=1.1,
            use_cache=True,
        )
        
        # Decode response
        input_ids_len = inputs.input_ids.shape[1]
        generated_text_ids = generated_ids[:, input_ids_len:]
        image_description = processor_avision.batch_decode(
            generated_text_ids, 
            skip_special_tokens=True
        )[0]
        
        gen_time = time.time() - gen_start
        logger.info(f"Vision model processing completed in {gen_time:.2f}s")
        logger.info(f"Generated description: {image_description[:100]}...")
        
        return image_description
        
    except Exception as e:
        logger.error(f"Error in vision model processing: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Vision model processing failed: {str(e)}"
        )


async def generate_seo_description(
    image_description: str,
    properties: ProductProperties
) -> str:
    """
    Generate SEO-optimized description using Avibe text model.
    
    Args:
        image_description: Description from vision model
        properties: Product properties
        
    Returns:
        SEO-optimized product description
    """
    try:
        logger.info("Generating SEO description with Avibe model")
        gen_start = time.time()
        
        # Prepare comprehensive prompt in Russian
        prompt_parts = [
            "Создай привлекательное SEO-оптимизированное описание товара на основе следующей информации:\n",
            f"\nОписание изображения: {image_description}\n",
            "\nХарактеристики товара:"
        ]
        
        if properties.name:
            prompt_parts.append(f"\n- Название: {properties.name}")
        if properties.brand:
            prompt_parts.append(f"\n- Бренд: {properties.brand}")
        if properties.category:
            prompt_parts.append(f"\n- Категория: {properties.category}")
        if properties.color:
            prompt_parts.append(f"\n- Цвет: {properties.color}")
        if properties.material:
            prompt_parts.append(f"\n- Материал: {properties.material}")
        if properties.size:
            prompt_parts.append(f"\n- Размер: {properties.size}")
        if properties.price:
            prompt_parts.append(f"\n- Цена: {properties.price} руб.")
        if properties.additional_info:
            prompt_parts.append(f"\n- Дополнительно: {json.dumps(properties.additional_info, ensure_ascii=False)}")
            
        prompt_parts.append("\n\nСоздай подробное, продающее описание товара для интернет-магазина. Включи ключевые преимущества, особенности и призыв к действию.")
        
        full_prompt = "".join(prompt_parts)
        logger.info(f"SEO prompt: {full_prompt[:150]}...")
        
        # Prepare messages for chat template
        messages = [{"role": "user", "content": full_prompt}]
        text = tokenizer_avibe.apply_chat_template(
            messages, 
            tokenize=False, 
            add_generation_prompt=True
        )
        inputs = tokenizer_avibe([text], return_tensors="pt").to(model_avibe.device)
        
        logger.info(f"Input tokens: {inputs.input_ids.shape[1]}")
        
        # Generate SEO description
        generated_ids = model_avibe.generate(
            **inputs,
            max_new_tokens=512,
            do_sample=True,
            temperature=0.7,
            top_p=0.9,
            repetition_penalty=1.1,
            pad_token_id=tokenizer_avibe.eos_token_id,
            use_cache=True,
        )
        
        # Decode response
        input_len = inputs.input_ids.shape[1]
        gen_ids = generated_ids[:, input_len:]
        seo_description = tokenizer_avibe.decode(gen_ids[0], skip_special_tokens=True)
        
        gen_time = time.time() - gen_start
        logger.info(f"SEO description generation completed in {gen_time:.2f}s")
        logger.info(f"Generated SEO description: {seo_description[:100]}...")
        
        return seo_description.strip()
        
    except Exception as e:
        logger.error(f"Error in SEO description generation: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"SEO description generation failed: {str(e)}"
        )


# ============================================================================
# API Endpoints
# ============================================================================

@app.get("/", response_model=Dict[str, str])
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Product SEO Description API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        timestamp=datetime.now().isoformat(),
        version="1.0.0"
    )


@app.post(
    "/api/v1/generate-description",
    response_model=SEODescriptionResponse,
    status_code=status.HTTP_200_OK,
    summary="Generate SEO-optimized product description",
    description="Upload product image and properties to generate SEO-optimized description"
)
async def generate_description(
    image: UploadFile = File(..., description="Product image file (JPEG, PNG, WebP)"),
    properties: str = Form(..., description="JSON string with product properties")
):
    """
    Main endpoint for generating SEO-optimized product descriptions.
    
    **Process:**
    1. Receives product image and properties
    2. Validates input data
    3. Processes image with vision model
    4. Generates SEO description with text model
    5. Returns combined results
    
    **Example properties JSON:**
    ```json
    {
        "name": "Leather Jacket",
        "color": "Black",
        "material": "Genuine Leather",
        "brand": "Premium Brand",
        "size": "L",
        "category": "Outerwear",
        "price": 299.99
    }
    ```
    """
    start_time = datetime.now()
    
    try:
        # Validate image file
        if not image.content_type or not image.content_type.startswith('image/'):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid file type. Expected image, got: {image.content_type}"
            )
        
        # Validate file size (max 10MB)
        MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
        image_data = await image.read()
        
        if len(image_data) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"File too large. Maximum size: {MAX_FILE_SIZE / 1024 / 1024}MB"
            )
        
        logger.info(f"Received image: {image.filename}, size: {len(image_data)} bytes")
        
        # Parse and validate properties
        try:
            properties_dict = json.loads(properties)
            product_properties = ProductProperties(**properties_dict)
        except json.JSONDecodeError as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid JSON in properties: {str(e)}"
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid properties format: {str(e)}"
            )
        
        logger.info(f"Parsed properties: {product_properties.dict()}")
        
        # Step 1: Process image with vision model
        image_description = await process_image_with_vision_model(
            image_data,
            product_properties
        )
        
        # Step 2: Generate SEO description
        final_description = await generate_seo_description(
            image_description,
            product_properties
        )
        
        # Calculate processing time
        processing_time = (datetime.now() - start_time).total_seconds()
        
        # Prepare response
        response = SEODescriptionResponse(
            success=True,
            image_description=image_description,
            final_description=final_description,
            metadata={
                "processing_time_seconds": round(processing_time, 2),
                "timestamp": datetime.now().isoformat(),
                "image_filename": image.filename,
                "image_size_bytes": len(image_data),
                "product_name": product_properties.name
            }
        )
        
        logger.info(f"Successfully generated description in {processing_time:.2f}s")
        return response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@app.post(
    "/api/v1/generate-description-batch",
    summary="Batch process multiple products (future feature)",
    description="Process multiple products in a single request"
)
async def generate_description_batch():
    """
    Batch endpoint for processing multiple products.
    This is a placeholder for future implementation.
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Batch processing not yet implemented"
    )


# ============================================================================
# Exception Handlers
# ============================================================================

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Custom HTTP exception handler"""
    logger.error(f"HTTP error: {exc.status_code} - {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": exc.detail,
            "timestamp": datetime.now().isoformat()
        }
    )


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """General exception handler"""
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "success": False,
            "error": "Internal server error",
            "timestamp": datetime.now().isoformat()
        }
    )


# ============================================================================
# Application Startup/Shutdown Events
# ============================================================================

@app.on_event("startup")
async def startup_event():
    """Initialize resources on startup"""
    global tokenizer_avibe, model_avibe, processor_avision, model_avision
    
    logger.info("=" * 70)
    logger.info("🚀 Product SEO Description API Starting...")
    logger.info("=" * 70)
    
    # Check GPU availability
    if torch.cuda.is_available():
        logger.info(f"🎯 Using GPU: {torch.cuda.get_device_name(0)}")
        logger.info(f"💾 Available GPU memory: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.2f} GB")
    else:
        logger.warning("⚠️  No GPU available, using CPU (will be slower)")
    
    # Load Avibe (text model)
    logger.info("📥 Loading Avibe (text model)...")
    start_time = time.time()
    try:
        tokenizer_avibe = AutoTokenizer.from_pretrained(
            "AvitoTech/avibe",
            cache_dir=VIBE_TOKENIZER_DIR,
            local_files_only=True
        )
        model_avibe = AutoModelForCausalLM.from_pretrained(
            "AvitoTech/avibe",
            cache_dir=VIBE_MODEL_DIR,
            torch_dtype=torch.float16,
            device_map="cuda:0" if torch.cuda.is_available() else "cpu",
            local_files_only=True,
            low_cpu_mem_usage=True,
        )
        logger.info(f"✅ Avibe loaded in {time.time() - start_time:.2f}s")
    except Exception as e:
        logger.error(f"❌ Failed to load Avibe: {str(e)}")
        raise
    
    # Load Avision (vision model)
    logger.info("📥 Loading Avision (vision model)...")
    start_time = time.time()
    try:
        processor_avision = AutoProcessor.from_pretrained(
            VISION_SNAPSHOT_DIR,
            local_files_only=True
        )
        model_avision = AutoModelForImageTextToText.from_pretrained(
            VISION_SNAPSHOT_DIR,
            torch_dtype=torch.float16,
            device_map="cuda:0" if torch.cuda.is_available() else "cpu",
            local_files_only=True,
            low_cpu_mem_usage=True,
        )
        logger.info(f"✅ Avision loaded in {time.time() - start_time:.2f}s")
    except Exception as e:
        logger.error(f"❌ Failed to load Avision: {str(e)}")
        raise
    
    logger.info("=" * 70)
    logger.info("🎉 All models loaded! Server ready")
    logger.info("=" * 70)
    logger.info("📍 API Documentation: http://localhost:8000/docs")
    logger.info("📍 Health Check: http://localhost:8000/health")
    logger.info("=" * 70)


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup resources on shutdown"""
    logger.info("API shutting down...")
    # TODO: Cleanup model resources if needed


# ============================================================================
# Main Entry Point
# ============================================================================

if __name__ == "__main__":
    # Configuration
    HOST = os.getenv("API_HOST", "0.0.0.0")
    PORT = int(os.getenv("API_PORT", "8000"))
    RELOAD = os.getenv("API_RELOAD", "true").lower() == "true"
    
    logger.info(f"Starting server on {HOST}:{PORT}")
    
    uvicorn.run(
        "main:app",
        host=HOST,
        port=PORT,
        reload=RELOAD,
        log_level="info"
    )

