import face_recognition
import os
import pickle

def generate_encodings():
    known_encodings = []
    known_names = []
    path = 'known_faces'

    # 1. Loop through every image in the folder
    for file in os.listdir(path):
        # Load the image
        img = face_recognition.load_image_file(f"{path}/{file}")
        
        # 2. Convert face to 128 mathematical measurements (Encoding)
        # We take [0] because we assume there is only one face per photo
        encoding = face_recognition.face_encodings(img)[0]
        
        known_encodings.append(encoding)
        # Use the filename (without .jpg) as the name
        known_names.append(os.path.splitext(file)[0])
        print(f"Learned face for: {file}")

    # 3. Save this 'Memory' to a file so app.py can use it later
    data = {"encodings": known_encodings, "names": known_names}
    with open("database/encodings.pickle", "wb") as f:
        f.write(pickle.dumps(data))
    
    print("AI Memory saved successfully!")

if __name__ == "__main__":
    generate_encodings()