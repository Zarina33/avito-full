"""
Example client for Product SEO Description API

This script demonstrates how to use the API from Python.
"""

import requests
import json
import sys
from pathlib import Path
from typing import Dict, Any, Optional


class ProductSEOClient:
    """Client for Product SEO Description API"""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        """
        Initialize the client
        
        Args:
            base_url: Base URL of the API
        """
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
    
    def health_check(self) -> Dict[str, Any]:
        """
        Check API health status
        
        Returns:
            Health status response
        """
        url = f"{self.base_url}/health"
        response = self.session.get(url)
        response.raise_for_status()
        return response.json()
    
    def generate_description(
        self,
        image_path: str,
        properties: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Generate SEO-optimized product description
        
        Args:
            image_path: Path to product image file
            properties: Dictionary with product properties
            
        Returns:
            API response with image_description and final_description
            
        Raises:
            FileNotFoundError: If image file doesn't exist
            requests.HTTPError: If API request fails
        """
        image_path = Path(image_path)
        
        if not image_path.exists():
            raise FileNotFoundError(f"Image file not found: {image_path}")
        
        url = f"{self.base_url}/api/v1/generate-description"
        
        with open(image_path, "rb") as image_file:
            files = {
                "image": (image_path.name, image_file, "image/jpeg")
            }
            data = {
                "properties": json.dumps(properties)
            }
            
            response = self.session.post(url, files=files, data=data)
            response.raise_for_status()
            
        return response.json()
    
    def close(self):
        """Close the session"""
        self.session.close()


def example_1_basic_usage():
    """Example 1: Basic usage"""
    print("\n" + "="*60)
    print("EXAMPLE 1: Basic Usage")
    print("="*60)
    
    # Initialize client
    client = ProductSEOClient(base_url="http://localhost:8000")
    
    try:
        # Check API health
        print("\n1. Checking API health...")
        health = client.health_check()
        print(f"   Status: {health['status']}")
        print(f"   Version: {health['version']}")
        
        # Prepare product properties
        properties = {
            "name": "Classic Leather Jacket",
            "color": "Black",
            "material": "Genuine Leather",
            "brand": "Premium Fashion",
            "size": "L",
            "category": "Outerwear",
            "price": 299.99
        }
        
        # Generate description
        print("\n2. Generating product description...")
        print(f"   Image: car5.jpeg")
        print(f"   Properties: {json.dumps(properties, indent=6)}")
        
        result = client.generate_description(
            image_path="car5.jpeg",
            properties=properties
        )
        
        # Display results
        print("\n3. Results:")
        print("\n   📸 Image Description:")
        print(f"   {result['image_description']}")
        
        print("\n   📝 Final SEO Description:")
        print(f"   {result['final_description'][:200]}...")
        
        print(f"\n   ⏱️  Processing time: {result['metadata']['processing_time_seconds']}s")
        print(f"   ✅ Success!")
        
    except FileNotFoundError as e:
        print(f"\n   ❌ Error: {e}")
        print("   Please make sure 'car5.jpeg' exists or change the image path")
    except requests.HTTPError as e:
        print(f"\n   ❌ API Error: {e}")
        print(f"   Response: {e.response.json()}")
    except Exception as e:
        print(f"\n   ❌ Unexpected error: {e}")
    finally:
        client.close()


def example_2_minimal_properties():
    """Example 2: Minimal properties"""
    print("\n" + "="*60)
    print("EXAMPLE 2: Minimal Properties")
    print("="*60)
    
    client = ProductSEOClient()
    
    try:
        # Minimal properties - only name
        properties = {
            "name": "Stylish Product"
        }
        
        print("\n1. Generating with minimal properties...")
        print(f"   Properties: {json.dumps(properties, indent=6)}")
        
        result = client.generate_description(
            image_path="car5.jpeg",
            properties=properties
        )
        
        print("\n2. Results:")
        print(f"   Image Description: {result['image_description'][:100]}...")
        print(f"   Final Description: {result['final_description'][:100]}...")
        print(f"   ✅ Success!")
        
    except Exception as e:
        print(f"\n   ❌ Error: {e}")
    finally:
        client.close()


def example_3_full_properties():
    """Example 3: Full properties with additional info"""
    print("\n" + "="*60)
    print("EXAMPLE 3: Full Properties with Additional Info")
    print("="*60)
    
    client = ProductSEOClient()
    
    try:
        # Full properties with additional info
        properties = {
            "name": "Premium Leather Jacket",
            "color": "Black",
            "material": "Genuine Italian Leather",
            "brand": "Luxury Fashion House",
            "size": "L",
            "category": "Men's Outerwear",
            "price": 599.99,
            "additional_info": {
                "season": "Fall/Winter",
                "style": "Classic Biker",
                "care": "Professional leather cleaning",
                "origin": "Made in Italy",
                "warranty": "2 years",
                "features": [
                    "YKK zippers",
                    "Quilted lining",
                    "Multiple pockets"
                ]
            }
        }
        
        print("\n1. Generating with full properties...")
        print(f"   Properties: {json.dumps(properties, indent=6)}")
        
        result = client.generate_description(
            image_path="car5.jpeg",
            properties=properties
        )
        
        print("\n2. Full Results:")
        print("\n" + "-"*60)
        print("IMAGE DESCRIPTION:")
        print("-"*60)
        print(result['image_description'])
        
        print("\n" + "-"*60)
        print("FINAL SEO DESCRIPTION:")
        print("-"*60)
        print(result['final_description'])
        
        print("\n" + "-"*60)
        print("METADATA:")
        print("-"*60)
        print(json.dumps(result['metadata'], indent=2))
        
        print(f"\n✅ Success!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
    finally:
        client.close()


def example_4_error_handling():
    """Example 4: Error handling"""
    print("\n" + "="*60)
    print("EXAMPLE 4: Error Handling")
    print("="*60)
    
    client = ProductSEOClient()
    
    # Test 1: Non-existent image
    print("\n1. Testing with non-existent image...")
    try:
        result = client.generate_description(
            image_path="nonexistent.jpg",
            properties={"name": "Test"}
        )
    except FileNotFoundError as e:
        print(f"   ✅ Correctly caught error: {e}")
    except Exception as e:
        print(f"   ❌ Unexpected error: {e}")
    
    # Test 2: Invalid API URL
    print("\n2. Testing with invalid API URL...")
    bad_client = ProductSEOClient(base_url="http://localhost:9999")
    try:
        health = bad_client.health_check()
    except requests.ConnectionError:
        print(f"   ✅ Correctly caught connection error")
    except Exception as e:
        print(f"   ❌ Unexpected error: {e}")
    finally:
        bad_client.close()
    
    client.close()


def example_5_batch_processing():
    """Example 5: Processing multiple products"""
    print("\n" + "="*60)
    print("EXAMPLE 5: Batch Processing Multiple Products")
    print("="*60)
    
    client = ProductSEOClient()
    
    # Multiple products
    products = [
        {
            "image": "car5.jpeg",
            "properties": {
                "name": "Product 1",
                "category": "Category A",
                "price": 99.99
            }
        },
        {
            "image": "car5.jpeg",
            "properties": {
                "name": "Product 2",
                "category": "Category B",
                "price": 149.99
            }
        },
        {
            "image": "car5.jpeg",
            "properties": {
                "name": "Product 3",
                "category": "Category C",
                "price": 199.99
            }
        }
    ]
    
    try:
        results = []
        
        print(f"\nProcessing {len(products)} products...\n")
        
        for i, product in enumerate(products, 1):
            print(f"{i}. Processing {product['properties']['name']}...")
            
            try:
                result = client.generate_description(
                    image_path=product["image"],
                    properties=product["properties"]
                )
                results.append({
                    "product": product["properties"]["name"],
                    "success": True,
                    "description": result["final_description"][:100] + "..."
                })
                print(f"   ✅ Success")
            except Exception as e:
                results.append({
                    "product": product["properties"]["name"],
                    "success": False,
                    "error": str(e)
                })
                print(f"   ❌ Failed: {e}")
        
        # Summary
        print("\n" + "-"*60)
        print("BATCH PROCESSING SUMMARY:")
        print("-"*60)
        
        successful = sum(1 for r in results if r["success"])
        print(f"Total: {len(results)}")
        print(f"Successful: {successful}")
        print(f"Failed: {len(results) - successful}")
        
        print("\nResults:")
        for result in results:
            status = "✅" if result["success"] else "❌"
            print(f"\n{status} {result['product']}")
            if result["success"]:
                print(f"   {result['description']}")
            else:
                print(f"   Error: {result['error']}")
        
    except Exception as e:
        print(f"\n❌ Batch processing error: {e}")
    finally:
        client.close()


def main():
    """Run all examples"""
    print("\n" + "="*60)
    print("🚀 PRODUCT SEO DESCRIPTION API - CLIENT EXAMPLES")
    print("="*60)
    print("\nMake sure the API is running:")
    print("  uvicorn main:app --reload")
    print("\nPress Enter to continue...")
    input()
    
    examples = [
        ("Basic Usage", example_1_basic_usage),
        ("Minimal Properties", example_2_minimal_properties),
        ("Full Properties", example_3_full_properties),
        ("Error Handling", example_4_error_handling),
        ("Batch Processing", example_5_batch_processing),
    ]
    
    for i, (name, func) in enumerate(examples, 1):
        try:
            func()
        except KeyboardInterrupt:
            print("\n\n⚠️  Interrupted by user")
            break
        except Exception as e:
            print(f"\n❌ Example '{name}' failed: {e}")
        
        if i < len(examples):
            print("\n" + "-"*60)
            print("Press Enter for next example...")
            try:
                input()
            except KeyboardInterrupt:
                print("\n\n⚠️  Interrupted by user")
                break
    
    print("\n" + "="*60)
    print("✅ All examples completed!")
    print("="*60)


if __name__ == "__main__":
    # Check if API is running
    try:
        response = requests.get("http://localhost:8000/health", timeout=2)
        if response.status_code == 200:
            main()
        else:
            print("❌ API is not responding correctly")
            print("Please start the API: uvicorn main:app --reload")
    except requests.ConnectionError:
        print("❌ Cannot connect to API at http://localhost:8000")
        print("\nPlease start the API first:")
        print("  uvicorn main:app --reload")
        print("\nThen run this script again.")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

