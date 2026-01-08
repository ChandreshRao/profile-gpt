"""Utility functions for loading content from remote URLs"""
import io
from typing import Tuple

import requests
from pypdf import PdfReader
from pypdf.errors import PdfStreamError


def _fetch_bytes(url: str, timeout: Tuple[int, int] = (5, 20)) -> bytes:
    """Fetch raw bytes from a URL with timeout"""
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()
    return response.content


def load_pdf_text_from_url(url: str) -> str:
    """Extract text from a remote PDF URL
    
    Args:
        url: Direct HTTP(S) URL to a PDF file
        
    Returns:
        Extracted text from all pages of the PDF
        
    Raises:
        ValueError: If the URL doesn't return a valid PDF file
        requests.HTTPError: If the URL is not accessible
    """
    try:
        pdf_bytes = _fetch_bytes(url)
        
        # Validate that we received actual content
        if len(pdf_bytes) == 0:
            raise ValueError(f"URL returned empty content: {url}")
        
        # Check if content starts with PDF header
        if not pdf_bytes.startswith(b'%PDF'):
            # Try to decode first 200 bytes to show what we got
            preview = pdf_bytes[:200].decode('utf-8', errors='replace')
            raise ValueError(
                f"URL does not return a valid PDF file. "
                f"Received content starts with: {preview[:100]}... "
                f"Please verify the URL: {url}"
            )
        
        reader = PdfReader(io.BytesIO(pdf_bytes))
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
        return text
        
    except PdfStreamError as e:
        raise ValueError(
            f"Failed to parse PDF from URL: {url}. "
            f"The file may be corrupted or not a valid PDF. Error: {str(e)}"
        ) from e
    except requests.RequestException as e:
        raise ValueError(
            f"Failed to download from URL: {url}. "
            f"Error: {str(e)}"
        ) from e


def load_text_from_url(url: str) -> str:
    """Load UTF-8 text content from a remote URL
    
    Args:
        url: Direct HTTP(S) URL to a text file
        
    Returns:
        Text content from the file
    """
    response = requests.get(url, timeout=(5, 10))
    response.raise_for_status()
    response.encoding = response.encoding or "utf-8"
    return response.text
