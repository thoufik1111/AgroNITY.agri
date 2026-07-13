import joblib
import os

INPUT_MODEL = "agri_model.pkl"
OUTPUT_MODEL = "agri_model_compressed.pkl"

print("Loading original model...")
model = joblib.load(INPUT_MODEL)

print("Saving compressed model...")
joblib.dump(
    model,
    OUTPUT_MODEL,
    compress=("lz4", 3)
)

original_size = os.path.getsize(INPUT_MODEL) / (1024 * 1024)
compressed_size = os.path.getsize(OUTPUT_MODEL) / (1024 * 1024)

print(f"Original size   : {original_size:.2f} MB")
print(f"Compressed size : {compressed_size:.2f} MB")
