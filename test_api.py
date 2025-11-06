"""
Test script for Product SEO Description API
"""

import requests
import json
import os
from pathlib import Path


def test_health_check():
    """Test health check endpoint"""
    print("\n" + "="*60)
    print("TEST 1: Health Check")
    print("="*60)
    
    url = "http://localhost:8000/health"
    
    try:
        response = requests.get(url)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            print("✅ Health check passed!")
            return True
        else:
            print("❌ Health check failed!")
            return False
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        print("Make sure the API is running: uvicorn main:app --reload")
        return False


def test_root_endpoint():
    """Test root endpoint"""
    print("\n" + "="*60)
    print("TEST 2: Root Endpoint")
    print("="*60)
    
    url = "http://localhost:8000/"
    
    try:
        response = requests.get(url)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            print("✅ Root endpoint test passed!")
            return True
        else:
            print("❌ Root endpoint test failed!")
            return False
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False


def test_generate_description():
    """Test main description generation endpoint"""
    print("\n" + "="*60)
    print("TEST 3: Generate Description")
    print("="*60)
    
    url = "http://localhost:8000/api/v1/generate-description"
    
    # Prepare test data
    properties = {
        "name": "Premium Leather Jacket",
        "color": "Black",
        "material": "Genuine Leather",
        "brand": "Fashion Elite",
        "size": "L",
        "category": "Outerwear",
        "price": 299.99,
        "additional_info": {
            "season": "Winter",
            "style": "Classic",
            "care": "Professional cleaning recommended"
        }
    }
    
    # Check if test image exists
    test_image_path = Path("car5.jpeg")
    if not test_image_path.exists():
        print(f"⚠️  Test image not found: {test_image_path}")
        print("Creating a dummy test image...")
        
        try:
            from PIL import Image
            # Create a simple test image
            img = Image.new('RGB', (800, 600), color='black')
            img.save("test_product.jpg")
            test_image_path = Path("test_product.jpg")
            print("✅ Created test image: test_product.jpg")
        except Exception as e:
            print(f"❌ Could not create test image: {str(e)}")
            return False
    
    try:
        # Send request
        with open(test_image_path, "rb") as image_file:
            files = {
                "image": (test_image_path.name, image_file, "image/jpeg")
            }
            data = {
                "properties": json.dumps(properties)
            }
            
            print(f"\nSending request to: {url}")
            print(f"Image: {test_image_path.name}")
            print(f"Properties: {json.dumps(properties, indent=2)}")
            print("\nWaiting for response...")
            
            response = requests.post(url, files=files, data=data)
            
            print(f"\nStatus Code: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                print("\n" + "-"*60)
                print("RESPONSE:")
                print("-"*60)
                print(f"\nSuccess: {result['success']}")
                print(f"\n📸 Image Description:")
                print(result['image_description'])
                print(f"\n📝 Final SEO Description:")
                print(result['final_description'])
                print(f"\n📊 Metadata:")
                print(json.dumps(result['metadata'], indent=2))
                print("\n✅ Description generation test passed!")
                return True
            else:
                print(f"\n❌ Request failed!")
                print(f"Response: {json.dumps(response.json(), indent=2)}")
                return False
                
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False


def test_invalid_image():
    """Test with invalid image file"""
    print("\n" + "="*60)
    print("TEST 4: Invalid Image (Error Handling)")
    print("="*60)
    
    url = "http://localhost:8000/api/v1/generate-description"
    
    properties = {
        "name": "Test Product",
        "category": "Test"
    }
    
    try:
        # Create a text file instead of image
        with open("test_invalid.txt", "w") as f:
            f.write("This is not an image")
        
        with open("test_invalid.txt", "rb") as file:
            files = {
                "image": ("test.txt", file, "text/plain")
            }
            data = {
                "properties": json.dumps(properties)
            }
            
            response = requests.post(url, files=files, data=data)
            
            print(f"Status Code: {response.status_code}")
            print(f"Response: {json.dumps(response.json(), indent=2)}")
            
            if response.status_code == 400:
                print("✅ Error handling test passed! (Correctly rejected invalid file)")
                return True
            else:
                print("⚠️  Expected 400 status code for invalid file")
                return False
                
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False
    finally:
        # Cleanup
        if os.path.exists("test_invalid.txt"):
            os.remove("test_invalid.txt")


def test_invalid_json():
    """Test with invalid JSON properties"""
    print("\n" + "="*60)
    print("TEST 5: Invalid JSON (Error Handling)")
    print("="*60)
    
    url = "http://localhost:8000/api/v1/generate-description"
    
    # Check if test image exists
    test_image_path = Path("car5.jpeg")
    if not test_image_path.exists():
        test_image_path = Path("test_product.jpg")
        if not test_image_path.exists():
            print("⚠️  No test image available, skipping test")
            return True
    
    try:
        with open(test_image_path, "rb") as image_file:
            files = {
                "image": (test_image_path.name, image_file, "image/jpeg")
            }
            data = {
                "properties": "invalid json {{"  # Invalid JSON
            }
            
            response = requests.post(url, files=files, data=data)
            
            print(f"Status Code: {response.status_code}")
            print(f"Response: {json.dumps(response.json(), indent=2)}")
            
            if response.status_code == 400:
                print("✅ JSON validation test passed! (Correctly rejected invalid JSON)")
                return True
            else:
                print("⚠️  Expected 400 status code for invalid JSON")
                return False
                
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False


def run_all_tests():
    """Run all tests"""
    print("\n" + "="*60)
    print("🧪 PRODUCT SEO DESCRIPTION API - TEST SUITE")
    print("="*60)
    
    tests = [
        ("Health Check", test_health_check),
        ("Root Endpoint", test_root_endpoint),
        ("Generate Description", test_generate_description),
        ("Invalid Image Handling", test_invalid_image),
        ("Invalid JSON Handling", test_invalid_json),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n❌ Test '{test_name}' crashed: {str(e)}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "="*60)
    print("📊 TEST SUMMARY")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    print("\n" + "-"*60)
    print(f"Total: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
    print("="*60)
    
    if passed == total:
        print("\n🎉 All tests passed!")
    else:
        print(f"\n⚠️  {total - passed} test(s) failed")
    
    # Cleanup
    if os.path.exists("test_product.jpg"):
        os.remove("test_product.jpg")
        print("\n🧹 Cleaned up test files")


if __name__ == "__main__":
    run_all_tests()

