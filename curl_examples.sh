#!/bin/bash

# ============================================================================
# Product SEO Description API - cURL Examples
# ============================================================================
# 
# Этот скрипт содержит примеры запросов к API через cURL
# Использование: bash curl_examples.sh
#

API_URL="http://localhost:8000"
IMAGE_FILE="car5.jpeg"

echo "============================================================"
echo "Product SEO Description API - cURL Examples"
echo "============================================================"
echo ""

# ============================================================================
# 1. Health Check
# ============================================================================
echo "1. Health Check"
echo "------------------------------------------------------------"
echo "Request:"
echo "  curl -X GET \"${API_URL}/health\""
echo ""
echo "Response:"
curl -s -X GET "${API_URL}/health" | python -m json.tool
echo ""
echo ""

# ============================================================================
# 2. Root Endpoint
# ============================================================================
echo "2. Root Endpoint"
echo "------------------------------------------------------------"
echo "Request:"
echo "  curl -X GET \"${API_URL}/\""
echo ""
echo "Response:"
curl -s -X GET "${API_URL}/" | python -m json.tool
echo ""
echo ""

# ============================================================================
# 3. Generate Description - Minimal Properties
# ============================================================================
echo "3. Generate Description - Minimal Properties"
echo "------------------------------------------------------------"
echo "Request:"
cat << 'EOF'
  curl -X POST "http://localhost:8000/api/v1/generate-description" \
    -F "image=@car5.jpeg" \
    -F 'properties={"name":"Test Product"}'
EOF
echo ""
echo "Response:"
curl -s -X POST "${API_URL}/api/v1/generate-description" \
  -F "image=@${IMAGE_FILE}" \
  -F 'properties={"name":"Test Product"}' | python -m json.tool
echo ""
echo ""

# ============================================================================
# 4. Generate Description - Full Properties
# ============================================================================
echo "4. Generate Description - Full Properties"
echo "------------------------------------------------------------"
echo "Request:"
cat << 'EOF'
  curl -X POST "http://localhost:8000/api/v1/generate-description" \
    -F "image=@car5.jpeg" \
    -F 'properties={
      "name": "Premium Leather Jacket",
      "color": "Black",
      "material": "Genuine Leather",
      "brand": "Fashion Elite",
      "size": "L",
      "category": "Outerwear",
      "price": 299.99,
      "additional_info": {
        "season": "Winter",
        "style": "Classic"
      }
    }'
EOF
echo ""
echo "Response:"
curl -s -X POST "${API_URL}/api/v1/generate-description" \
  -F "image=@${IMAGE_FILE}" \
  -F 'properties={
    "name": "Premium Leather Jacket",
    "color": "Black",
    "material": "Genuine Leather",
    "brand": "Fashion Elite",
    "size": "L",
    "category": "Outerwear",
    "price": 299.99,
    "additional_info": {
      "season": "Winter",
      "style": "Classic"
    }
  }' | python -m json.tool
echo ""
echo ""

# ============================================================================
# 5. Generate Description - Different Product
# ============================================================================
echo "5. Generate Description - Different Product (Smartphone)"
echo "------------------------------------------------------------"
echo "Request:"
cat << 'EOF'
  curl -X POST "http://localhost:8000/api/v1/generate-description" \
    -F "image=@car5.jpeg" \
    -F 'properties={
      "name": "Smartphone Pro Max",
      "brand": "TechBrand",
      "category": "Electronics",
      "price": 999.99,
      "additional_info": {
        "screen": "6.7 inch",
        "memory": "256GB",
        "camera": "48MP"
      }
    }'
EOF
echo ""
echo "Response:"
curl -s -X POST "${API_URL}/api/v1/generate-description" \
  -F "image=@${IMAGE_FILE}" \
  -F 'properties={
    "name": "Smartphone Pro Max",
    "brand": "TechBrand",
    "category": "Electronics",
    "price": 999.99,
    "additional_info": {
      "screen": "6.7 inch",
      "memory": "256GB",
      "camera": "48MP"
    }
  }' | python -m json.tool
echo ""
echo ""

# ============================================================================
# 6. Error Handling - Invalid JSON
# ============================================================================
echo "6. Error Handling - Invalid JSON"
echo "------------------------------------------------------------"
echo "Request:"
cat << 'EOF'
  curl -X POST "http://localhost:8000/api/v1/generate-description" \
    -F "image=@car5.jpeg" \
    -F 'properties=invalid json'
EOF
echo ""
echo "Response:"
curl -s -X POST "${API_URL}/api/v1/generate-description" \
  -F "image=@${IMAGE_FILE}" \
  -F 'properties=invalid json' | python -m json.tool
echo ""
echo ""

# ============================================================================
# 7. API Documentation
# ============================================================================
echo "7. API Documentation URLs"
echo "------------------------------------------------------------"
echo "  Swagger UI:  ${API_URL}/docs"
echo "  ReDoc:       ${API_URL}/redoc"
echo "  OpenAPI:     ${API_URL}/openapi.json"
echo ""
echo ""

echo "============================================================"
echo "All examples completed!"
echo "============================================================"
echo ""
echo "To run individual examples, copy the curl commands above."
echo "To view API documentation, open: ${API_URL}/docs"
echo ""

