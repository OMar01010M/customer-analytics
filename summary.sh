# Copies all output files from the Docker container
# into the host ./results/ folder, then stops and removes the container.

# Find the container ID for the image 'customer-analytics'
CONTAINER_ID=$(docker ps -q --filter ancestor=customer-analytics)

if [ -z "$CONTAINER_ID" ]; then
    echo "No running container found for 'customer-analytics'."
    echo "Hint: Run your pipeline container first."
    exit 1
fi

echo "📦 Copying result files from container to ./results/ ..."

# Create results directory if not already there
mkdir -p ./results

# Copy expected output files (ignore missing ones)
docker cp $CONTAINER_ID:/app/pipeline/data_raw.csv ./results/ 2>/dev/null || true
docker cp $CONTAINER_ID:/app/pipeline/data_preprocessed.csv ./results/ 2>/dev/null || true
docker cp $CONTAINER_ID:/app/pipeline/insight1.txt ./results/ 2>/dev/null || true
docker cp $CONTAINER_ID:/app/pipeline/insight2.txt ./results/ 2>/dev/null || true
docker cp $CONTAINER_ID:/app/pipeline/insight3.txt ./results/ 2>/dev/null || true
docker cp $CONTAINER_ID:/app/pipeline/summary_plot.png ./results/ 2>/dev/null || true
docker cp $CONTAINER_ID:/app/pipeline/clusters.txt ./results/ 2>/dev/null || true

echo "All available output files have been copied to ./results/"

# Stop and remove the container
echo "Stopping container..."
docker stop $CONTAINER_ID >/dev/null

echo "Removing container..."
docker rm $CONTAINER_ID >/dev/null

echo "Cleanup complete! Results are saved in ./results/"
