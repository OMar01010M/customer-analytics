
# 1. Base image
FROM python:3.11-slim

# 2. Install required Python libraries
RUN pip install --no-cache-dir pandas numpy matplotlib seaborn scikit-learn scipy requests

# 3. Create the working directory
RUN mkdir -p /app/pipeline/

# 4. Set the working directory
WORKDIR /app/pipeline/

# 5. Copy all local files to the container
COPY . /app/pipeline/

# 6. Default command when container starts
CMD ["/bin/bash"]
