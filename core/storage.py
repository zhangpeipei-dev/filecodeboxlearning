import asyncio
import re
import datetime
from pathlib import Path


import aiohttp
import aiofiles
import aioboto3
from botocore.config import Config
from fastapi import HTTPException, Response, UploadFile
from fastapi.responses import FileResponse, StreamingResponse

from core.response import APIResponse
from core.settings import data_root, settings
from apps.base.models import FileCodes, UploadChunk
from core.utils import get_file_url, sanitize_filename