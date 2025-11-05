# YOLOv8 Candy Detection

This project uses YOLOv8 to detect and classify 11 different types of candy. The model is trained on a custom dataset to identify candies in various images.

![YOLOv8 Demo](httpss://user-images.githubusercontent.com/31566456/230910103-6113b671-b1e6-42d4-b7c1-7427c32087e5.gif)
*(You can replace this GIF with a screenshot of your own results!)*

---

### 🍬 Detected Classes (11)

This model is trained to identify the following classes:

1.  MMs_peanut
2.  MMs_regular
3.  airheads
4.  gummy_worms
5.  milky_way
6.  nerds
7.  skittles
8.  snickers
9.  starbust
10. three_musketeers
11. twizzlers

---

## 🔧 Installation

To set up the project, follow these steps.

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/your-repository-name.git](https://github.com/your-username/your-repository-name.git)
    cd your-repository-name
    ```

2.  **Create a virtual environment (Recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the required packages:**
    (It's a good idea to create a `requirements.txt` file by running `pip freeze > requirements.txt` and pushing it to GitHub. For now, users can install the main package.)
    ```bash
    pip install ultralytics
    ```

---

## 💾 Dataset

**The dataset is not included in this repository** due to its large size (and is ignored by `.gitignore`).

To run the training yourself, you must provide your own dataset and structure it as follows, which is the format expected by the `candy.yaml` file:

/my_dataset ├── train/ │ ├── images/ │ │ ├── img1.jpg │ │ └── ... │ └── labels/ │ ├── img1.txt │ └── ... ├── valid/ │ ├── images/ │ │ ├── img2.jpg │ │ └── ... │ └── labels/ │ ├── img2.txt │ └── ... │ └── candy.yaml

## 🚀 Usage

There are two main ways to use this project:

### 1. 🏋️‍♂️ Training the Model

You can train the model using the provided Python script or the YOLO CLI.

**Using the Python Script:**
The `YOLO.py` script is set up to start training.
```bash
python YOLO.py

