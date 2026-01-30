import boto3
import os
from django.conf import settings
from botocore.exceptions import ClientError
import shutil
from pathlib import Path


class S3Manager:
    def __init__(self):
        self.s3_client = boto3.client(
            's3',
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            region_name=settings.AWS_S3_REGION_NAME
        )
        self.bucket_name = settings.AWS_STORAGE_BUCKET_NAME

    def upload_file(self, file, file_path):
        """Upload file to S3 bucket"""
        try:
            self.s3_client.upload_fileobj(
                file,
                self.bucket_name,
                file_path,
                ExtraArgs={'ContentType': file.content_type}
            )
            return {
                'success': True,
                's3_path': f"s3://{self.bucket_name}/{file_path}",
                'url': f"https://{self.bucket_name}.s3.{settings.AWS_S3_REGION_NAME}.amazonaws.com/{file_path}"
            }
        except ClientError as e:
            return {
                'success': False,
                'error': str(e)
            }

    def delete_file(self, file_path):
        """Delete file from S3 bucket"""
        try:
            self.s3_client.delete_object(
                Bucket=self.bucket_name,
                Key=file_path
            )
            return {'success': True}
        except ClientError as e:
            return {'success': False, 'error': str(e)}

    def list_files(self, prefix):
        """List files in S3 bucket with prefix"""
        try:
            response = self.s3_client.list_objects_v2(
                Bucket=self.bucket_name,
                Prefix=prefix
            )
            return {
                'success': True,
                'files': response.get('Contents', [])
            }
        except ClientError as e:
            return {'success': False, 'error': str(e)}


class LocalFileManager:
    def __init__(self):
        self.storage_path = settings.DOCUMENTS_STORAGE_PATH

    def create_student_directory(self, registration_id, student_name):
        """Create directory for student with registration ID"""
        try:
            student_dir = os.path.join(
                self.storage_path,
                f"{registration_id}_{student_name.replace(' ', '_')}"
            )
            Path(student_dir).mkdir(parents=True, exist_ok=True)
            
            # Create subdirectories
            for subdir in ['education', 'documents', 'photos', 'signatures']:
                Path(os.path.join(student_dir, subdir)).mkdir(exist_ok=True)
            
            return {'success': True, 'path': student_dir}
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def save_file(self, file, student_dir, category='documents'):
        """Save file to local storage"""
        try:
            category_path = os.path.join(student_dir, category)
            Path(category_path).mkdir(parents=True, exist_ok=True)
            
            file_path = os.path.join(category_path, file.name)
            
            with open(file_path, 'wb+') as destination:
                for chunk in file.chunks():
                    destination.write(chunk)
            
            return {'success': True, 'path': file_path}
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def delete_student_directory(self, student_dir):
        """Delete student directory"""
        try:
            if os.path.exists(student_dir):
                shutil.rmtree(student_dir)
            return {'success': True}
        except Exception as e:
            return {'success': False, 'error': str(e)}


class FileManager:
    """Unified file manager for both S3 and local storage"""
    
    def __init__(self):
        self.s3_manager = S3Manager() if settings.AWS_ACCESS_KEY_ID else None
        self.local_manager = LocalFileManager()

    def upload_file(self, file, registration_id, student_name, category='documents'):
        """Upload file to both S3 and local storage"""
        results = {}
        
        # Upload to local storage
        student_dir = self.local_manager.create_student_directory(registration_id, student_name)
        if student_dir['success']:
            local_result = self.local_manager.save_file(file, student_dir['path'], category)
            results['local'] = local_result
        
        # Upload to S3 if configured
        if self.s3_manager:
            s3_path = f"students/{registration_id}/{category}/{file.name}"
            s3_result = self.s3_manager.upload_file(file, s3_path)
            results['s3'] = s3_result
        
        return results
