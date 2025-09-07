import os
import requests
from urllib.parse import urlparse
import uuid

def get_filename_from_url(url):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
    # If URL doesn't end with a filename, generate one
    if not filename or '.' not in filename:
        filename = f'image_{uuid.uuid4().hex}.jpg'
    
    return filename

def download_image(url, save_dir='Fetched_Images'):
    # Create directory if it doesn't exist
    os.makedirs(save_dir, exist_ok=True)
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise HTTPError for bad responses

        # Get filename
        filename = get_filename_from_url(url)
        save_path = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(save_path, 'wb') as f:
            f.write(response.content)

        print(f"✅ Image successfully downloaded and saved as: {save_path}")

    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error. Please check your internet connection or the URL.")
    except requests.exceptions.Timeout:
        print("❌ Request timed out.")
    except requests.exceptions.RequestException as err:
        print(f"❌ An error occurred: {err}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    url = input("Enter the image URL: ").strip()
    download_image(url)
