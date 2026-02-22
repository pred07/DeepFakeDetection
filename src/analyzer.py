from datetime import datetime

class InconsistencyAnalyzer:
    """
    Analyzes extracted metadata for inconsistencies and red flags.
    """
    
    def __init__(self):
        self.red_flags = [
            "ffmpeg", "adobe", "opencv", "handbrake", "capcut", "inshot", "remini", 
            "photoshop", "lightroom", "premiere", "magisto", "vivavideo", "kinemaster",
            "filmora", "davinci", "vegas", "canva", "picasa"
        ]

    def analyze(self, metadata):
        results = []
        
        if metadata['type'] == 'image':
            results.extend(self._analyze_image(metadata))
        else:
            results.extend(self._analyze_video(metadata))
            
        return results

    def _analyze_image(self, metadata):
        findings = []
        exif = metadata.get('exif', {})
        software = (metadata.get('software') or "").lower()
        
        # 1. AI/Editing Software Check
        # Explanation: Authentic photos usually contain camera make/model. Editing software often leaves footprint.
        for flag in self.red_flags:
            if flag in software or any(flag in str(val).lower() for val in exif.values()):
                findings.append({
                    'rule': 'Editing Software Signature',
                    'severity': 'High',
                    'description': f"Detected signature of editing/processing software: {flag}. This suggests the file has been modified or generated.",
                    'field': 'Software/Tags'
                })
                break

        # 2. Suspiciously Clean Metadata
        # Explanation: Original camera files have extensive EXIF data. Wiped metadata is common in deepfakes/manipulated content.
        if len(exif) < 5:
            findings.append({
                'rule': 'Minimal Metadata (Scrubbed)',
                'severity': 'Medium',
                'description': "Metadata is suspiciously minimal. Authentic images usually contain detailed camera and exposure settings.",
                'field': 'EXIF'
            })

        # 3. Missing Device Fingerprint
        # Explanation: Lack of Make/Model in a supposedly real photo is a RED FLAG.
        if not metadata.get('device') or not metadata.get('model'):
             findings.append({
                'rule': 'Missing Device Info',
                'severity': 'High',
                'description': "No camera manufacturer or model information found. Typical of AI-generated or heavily edited content.",
                'field': 'Make/Model'
            })

        # 4. Timestamp Inconsistency
        # Explanation: If modification time is significantly different or before creation, it implies manipulation.
        try:
            mod_time = datetime.fromisoformat(metadata['basic_info']['last_modified'])
            # Note: ctime on Windows is often creation time.
            create_time = datetime.fromisoformat(metadata['basic_info']['created'])
            if mod_time < create_time:
                findings.append({
                    'rule': 'Timestamp Anomaly',
                    'severity': 'Medium',
                    'description': "File modification timestamp precedes the creation timestamp. This can indicate clock tampering or file manipulation.",
                    'field': 'System Timestamps'
                })
        except:
            pass

        # 5. Metadata Density Analysis
        # Explanation: Highly manipulated files often have very high or very low metadata density relative to file size.
        meta_count = len(exif)
        if meta_count > 0 and meta_count < 10:
             findings.append({
                'rule': 'Low Metadata Density',
                'severity': 'Low',
                'description': "Low quantity of metadata tags detected. This is atypical for high-end digital cameras but common in social media exports or AI generations.",
                'field': 'Metadata Density'
            })

        return findings

    def _analyze_video(self, metadata):
        findings = []
        format_info = metadata.get('format', {})
        software = (metadata.get('software') or "").lower()
        
        # 1. AI/Editing Software Check
        for flag in self.red_flags:
            if flag in software:
                findings.append({
                    'rule': 'Encoder Signature',
                    'severity': 'High',
                    'description': f"Detected encoder/software signature: {flag}. Authentic mobile/camera recordings use internal hardware encoders.",
                    'field': 'Encoder'
                })
                break

        # 2. Stream Inconsistency
        streams = metadata.get('streams', [])
        has_audio = any(s.get('codec_type') == 'audio' for s in streams)
        if not has_audio:
            findings.append({
                'rule': 'Missing Audio Stream',
                'severity': 'Medium',
                'description': "The video has no audio stream. Many deepfake generations are natively silent.",
                'field': 'Streams'
            })

        # 3. Double Compression / Non-Standard Bitrate
        bitrate = int(format_info.get('bit_rate', 0))
        if bitrate > 0 and bitrate < 500000:
             findings.append({
                'rule': 'Extreme Compression',
                'severity': 'Low',
                'description': "Detected very low bitrate which may mask manipulation artifacts.",
                'field': 'Bitrate'
            })
            
        # 4. Non-Standard Duration/Timebase
        # Deepfakes often have perfectly rounded durations (e.g., exactly 10.00s) which is rare in raw captures.
        duration = float(format_info.get('duration', 0))
        if duration > 0 and duration == round(duration):
            findings.append({
                'rule': 'Synthetic Duration',
                'severity': 'Low',
                'description': "The video duration is an exact integer. Natural captures often have fractional durations due to variable frame rates.",
                'field': 'Duration'
            })

        return findings
