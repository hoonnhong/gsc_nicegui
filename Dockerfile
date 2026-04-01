# 국장님의 환경과 동일한 파이썬 3.14 이미지를 사용합니다
FROM python:3.14-rc-slim

# 작업 폴더 설정
WORKDIR /app

# NiceGUI 설치
RUN pip install nicegui

# 모든 파일을 서버로 복사
COPY . .

# 허깅페이스 전용 포트 열기
EXPOSE 7860

# 앱 실행
CMD ["python", "main.py"]