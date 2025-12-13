# 1. Start with a pre-built Python foundation (Linux + Python installed)
FROM python:3.9-slim

# 2. Create a folder inside the container to work in
WORKDIR /app

# 3. Copy our local "monitor.py" into the container's "/app" folder
COPY monitor.py .

# 4. Install the library we need (requests)
RUN pip install requests

# 5. The command to run when the container starts
CMD ["python", "monitor.py"]