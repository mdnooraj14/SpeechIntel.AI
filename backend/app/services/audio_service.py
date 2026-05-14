import os
import aiofiles
from fastapi import UploadFile
from app.core.config import settings

class AudioService:
    @staticmethod
    async def save_upload_file(upload_file: UploadFile) -> str:
        """
        Saves an uploaded audio file asynchronously to the local file system.
        Returns the absolute file path.
        """
        file_path = os.path.join(settings.UPLOAD_DIR, upload_file.filename)
        
        async with aiofiles.open(file_path, 'wb') as out_file:
            while content := await upload_file.read(1024 * 1024):  # 1MB chunks
                await out_file.write(content)
                
        return file_path
