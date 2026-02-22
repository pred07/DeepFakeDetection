import exifread
import ffmpeg
import os
import json
from datetime import datetime
from PIL import Image
from PIL.ExifTags import TAGS

class MetadataExtractor:
    """
    Extracts metadata from image and video files.
    """
    
    @staticmethod
    def extract_image_metadata(file_path):
        metadata = {
            'type': 'image',
            'basic_info': {},
            'exif': {},
            'software': None,
            'timestamps': {}
        }
        
        # Basic File info
        stat = os.stat(file_path)
        metadata['basic_info'] = {
            'file_size': stat.st_size,
            'extension': os.path.splitext(file_path)[1].lower(),
            'last_modified': datetime.fromtimestamp(stat.st_mtime).isoformat(),
            'last_accessed': datetime.fromtimestamp(stat.st_atime).isoformat(),
            'created': datetime.fromtimestamp(stat.st_ctime).isoformat()
        }

        # PIL Metadata (Basic)
        try:
            with Image.open(file_path) as img:
                metadata['basic_info']['format'] = img.format
                metadata['basic_info']['mode'] = img.mode
                metadata['basic_info']['size'] = img.size
                
                info = img._getexif()
                if info:
                    for tag, value in info.items():
                        decoded = TAGS.get(tag, tag)
                        metadata['exif'][str(decoded)] = str(value)
        except Exception as e:
            metadata['error_pil'] = str(e)

        # ExifRead (More detailed)
        try:
            with open(file_path, 'rb') as f:
                tags = exifread.process_file(f)
                for tag in tags.keys():
                    if tag not in ('JPEGThumbnail', 'TIFFThumbnail', 'Filename', 'EXIF MakerNote'):
                        metadata['exif'][tag] = str(tags[tag])
        except Exception as e:
            metadata['error_exifread'] = str(e)

        # Extract specific software/device tags
        metadata['software'] = metadata['exif'].get('Image Software') or metadata['exif'].get('Software')
        metadata['device'] = metadata['exif'].get('Image Make') or metadata['exif'].get('Make')
        metadata['model'] = metadata['exif'].get('Image Model') or metadata['exif'].get('Model')

        return metadata

    @staticmethod
    def extract_video_metadata(file_path):
        metadata = {
            'type': 'video',
            'basic_info': {},
            'streams': [],
            'format': {},
            'software': None
        }
        
        stat = os.stat(file_path)
        metadata['basic_info'] = {
            'file_size': stat.st_size,
            'extension': os.path.splitext(file_path)[1].lower(),
            'last_modified': datetime.fromtimestamp(stat.st_mtime).isoformat(),
            'last_accessed': datetime.fromtimestamp(stat.st_atime).isoformat(),
            'created': datetime.fromtimestamp(stat.st_ctime).isoformat()
        }

        try:
            probe = ffmpeg.probe(file_path)
            metadata['format'] = probe.get('format', {})
            metadata['streams'] = probe.get('streams', [])
            
            # Check for software signatures in tags
            tags = metadata['format'].get('tags', {})
            metadata['software'] = tags.get('encoder') or tags.get('major_brand') or tags.get('compatible_brands')
            
        except ffmpeg.Error as e:
            metadata['error_ffmpeg'] = str(e.stderr.decode())
        except Exception as e:
            metadata['error_video'] = str(e)

        return metadata

    def extract(self, file_path):
        ext = os.path.splitext(file_path)[1].lower()
        if ext in ['.jpg', '.jpeg', '.png', '.tiff', '.webp']:
            return self.extract_image_metadata(file_path)
        elif ext in ['.mp4', '.avi', '.mov', '.mkv']:
            return self.extract_video_metadata(file_path)
        else:
            raise ValueError(f"Unsupported file format: {ext}")
