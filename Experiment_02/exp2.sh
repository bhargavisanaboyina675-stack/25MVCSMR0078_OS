echo "FILE MANAGEMENT SYSTEM"

# Create a backup folder
mkdir -p Backup
# Get filename from user
echo "Enter file name:"
read filenamegit
# Check whether file exists
if [ -f "$filename" ]; then
    cp "$filename" Backup/
    echo "File copied successfully!"
else
    echo "File not found!"
fi

# Display text files using loop
echo "Text files in current directory:"

for file in *.txt
do
    if [ -f "$file" ]; then
        echo "$file"
    fi
done

echo "Experiment 2 completed!"
