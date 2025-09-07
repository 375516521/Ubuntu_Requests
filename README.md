Here's the README in bullet-point format:

---

# Image Downloader Script

A Python script to download images from a URL and save them to a specified folder.

## Features:

* Download images from any provided URL.
* Automatically handles filenames if not included in the URL.
* Creates a directory (`Fetched_Images`) to save the image.
* Graceful error handling for various exceptions (HTTP errors, timeouts, etc.).

## Requirements:

* Python 3.x
* `requests` library

### Install `requests`:

```bash
pip install requests
```

## Usage:

1. Clone or download the script.
2. Run the script in your terminal:

   ```bash
   python image_downloader.py
   ```
3. Enter the image URL when prompted:

   ```
   Enter the image URL: https://example.com/image.jpg
   ```
4. The script will:

   * Download the image.
   * Save it to the `Fetched_Images` directory.
   * Generate a random filename if one isn't provided in the URL.

## Customization:

* Change the download directory by modifying the `save_dir` parameter:

  ```python
  download_image(url, save_dir='Custom_Folder')
  ```
* Modify the filename generation or extension in the `get_filename_from_url` function.

## Example Output:

```
Enter the image URL: https://example.com/image.jpg
✅ Image successfully downloaded and saved as: Fetched_Images/image_1234abcd5678efgh.jpg
```

## Error Handling:

* **HTTP Errors**: Reports issues like 404 or 500.
* **Connection Errors**: Notifies when the connection fails.
* **Timeouts**: Alerts if the request times out.
* **General Errors**: Handles unexpected errors.

