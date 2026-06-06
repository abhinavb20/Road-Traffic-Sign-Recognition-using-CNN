import tkinter as tk
from tkinter import filedialog
from tkinter import *
from PIL import ImageTk, Image
import numpy as np
from keras.models import load_model

# Load trained model
model = load_model('model_RTSR.h5')

# Class labels
classes = {
    1:'Speed limit (20km/h)', 2:'Speed limit (30km/h)', 3:'Speed limit (50km/h)',
    4:'Speed limit (60km/h)', 5:'Speed limit (70km/h)', 6:'Speed limit (80km/h)',
    7:'End of speed limit (80km/h)', 8:'Speed limit (100km/h)', 9:'Speed limit (120km/h)',
    10:'No passing', 11:'No passing veh over 3.5 tons', 12:'Right-of-way at intersection',
    13:'Priority road', 14:'Yield', 15:'Stop', 16:'No vehicles',
    17:'Veh > 3.5 tons prohibited', 18:'No entry', 19:'General caution',
    20:'Dangerous curve left', 21:'Dangerous curve right', 22:'Double curve',
    23:'Bumpy road', 24:'Slippery road', 25:'Road narrows on the right',
    26:'Road work', 27:'Traffic signals', 28:'Pedestrians',
    29:'Children crossing', 30:'Bicycles crossing', 31:'Beware of ice/snow',
    32:'Wild animals crossing', 33:'End speed + passing limits',
    34:'Turn right ahead', 35:'Turn left ahead', 36:'Ahead only',
    37:'Go straight or right', 38:'Go straight or left',
    39:'Keep right', 40:'Keep left', 41:'Roundabout mandatory',
    42:'End of no passing', 43:'End no passing veh > 3.5 tons'
}

# Main window
root = tk.Tk()
root.title("Road Traffic Sign Recognition")
root.geometry("1300x800")
root.configure(bg="#F4F6FA")

selected_file = None

# Header
header = Frame(root, bg="#0B2C5D", height=110)
header.pack(fill="x")

heading = Label(
    header,
    text="ROAD TRAFFIC SIGN RECOGNITION",
    font=("Arial", 32, "bold"),
    bg="#0B2C5D",
    fg="white"
)
heading.pack(pady=25)

# Prediction title
prediction_title = Label(
    root,
    text="PREDICTION RESULT",
    font=("Arial", 18, "bold"),
    bg="#F4F6FA",
    fg="#2D5C9A"
)
prediction_title.pack(pady=(25, 10))

# Result box
result_frame = Frame(root, bg="white", bd=2, relief="groove")
result_frame.pack(pady=10, ipadx=120, ipady=20)

label = Label(
    result_frame,
    text="Select image and recognize",
    font=("Arial", 24, "bold"),
    bg="white",
    fg="#123B6D"
)
label.pack(pady=10)

sub_label = Label(
    result_frame,
    text="Traffic sign prediction will appear here",
    font=("Arial", 14),
    bg="white",
    fg="#555"
)
sub_label.pack()

# Sign image area
image_title = Label(
    root,
    text="DETECTED SIGN",
    font=("Arial", 16, "bold"),
    bg="#F4F6FA",
    fg="#2D5C9A"
)
image_title.pack(pady=(30, 10))

image_frame = Frame(root, bg="white", bd=2, relief="groove")
image_frame.pack(pady=10, ipadx=80, ipady=30)

sign_image = Label(image_frame, bg="white")
sign_image.pack()


def classify(file_path):
    image = Image.open(file_path)
    image = image.convert('RGB')
    image = image.resize((30, 30))

    image = np.array(image)
    image = np.expand_dims(image, axis=0)

    pred = model.predict(image)
    pred = np.argmax(pred, axis=1)[0]

    sign = classes[pred + 1]

    label.configure(text=sign)
    sub_label.configure(text="Prediction completed successfully")


def upload_image():
    global selected_file

    try:
        file_path = filedialog.askopenfilename()
        if not file_path:
            return

        selected_file = file_path

        uploaded = Image.open(file_path)
        uploaded.thumbnail((250, 250))

        im = ImageTk.PhotoImage(uploaded)
        sign_image.configure(image=im)
        sign_image.image = im

        label.configure(text="Image Selected")
        sub_label.configure(text="Click Recognize the Sign")

    except Exception as e:
        print(e)


def recognize_sign():
    if selected_file:
        classify(selected_file)


# Buttons
recognize_btn = Button(
    root,
    text="RECOGNIZE THE SIGN",
    command=recognize_sign,
    font=("Arial", 16, "bold"),
    bg="#1F4E8C",
    fg="white",
    padx=20,
    pady=12,
    relief="flat",
    cursor="hand2"
)
recognize_btn.pack(pady=20)

upload_btn = Button(
    root,
    text="SELECT A TRAFFIC SIGN",
    command=upload_image,
    font=("Arial", 16, "bold"),
    bg="#1F8A4D",
    fg="white",
    padx=20,
    pady=12,
    relief="flat",
    cursor="hand2"
)
upload_btn.pack(pady=10)

# Footer
footer = Label(
    root,
    text="Drive Safe. Follow Signs.",
    font=("Arial", 14, "bold"),
    bg="#F4F6FA",
    fg="#123B6D"
)
footer.pack(pady=25)

root.mainloop()
