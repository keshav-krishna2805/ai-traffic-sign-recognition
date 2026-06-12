# 🚦 AI Traffic Sign Recognition - Mini Project

Welcome to your AI project! I have organized the code into folders to make it clean and professional.

## 📂 Folder Structure
* `dataset/` - This is where you should put your downloaded images if you are training on your own computer.
* `models/` - This folder will hold your trained AI brain (`traffic_classifier.h5`).
* `src/` - Contains the logic and training code (`train.py`).
* `app/` - Contains your Streamlit web application front-end (`app.py`).
* `kaggle_train.py` - A special version of your training script designed specifically for Kaggle.

---

## ☁️ How to Train the AI on Kaggle (For Beginners)

Kaggle is fantastic because it gives you free access to powerful computers (GPUs) which train AI models much faster than a standard laptop. Here is exactly how to do it:

**Step 1: Create a Kaggle Notebook**
1. Log into [Kaggle.com](https://www.kaggle.com/).
2. Go to the dataset page: [German Traffic Sign Recognition Benchmark](https://www.kaggle.com/datasets/meowmeowmeowmeowmeow/gtsrb-german-traffic-sign).
3. Click the **"New Notebook"** button (this is Kaggle Lab).

**Step 2: Turn on the GPU (The AI Engine)**
1. On the right-hand side panel of your Kaggle Notebook, look for **Session Options**.
2. Click on **Accelerator** and select **GPU T4 x2** (or any available GPU). This will restart the notebook with a powerful graphics card attached.

**Step 3: Add the Training Code**
1. Open the `kaggle_train.py` file I created for you in your `mini_project` folder on your computer.
2. Select all the code inside it and **Copy** it.
3. Go back to your Kaggle Notebook. You will see a "cell" (a gray box where you can type).
4. **Paste** the code into that empty cell.

**Step 4: Run the Code!**
1. Click the "Play" triangle button on the left side of the cell.
2. The code will start running. It will load the images, build the neural network, and train it for 15 epochs. 
3. *Note: This will take a few minutes.*

**Step 5: Download Your Trained Model**
1. Once it finishes, look at the right-side panel again.
2. Scroll down until you see **Output** (under the "Data" tab).
3. Inside the Output folder (`/kaggle/working/`), you will see a file named `traffic_classifier.h5`.
4. Click the three dots next to it and select **Download**.

---

## 💻 How to Run the Web App on Your Laptop

Now that you have your trained `traffic_classifier.h5` model, let's run the web app!

**Step 1:** Move the downloaded `traffic_classifier.h5` file from your Downloads folder into the `mini_project/models/` folder.

**Step 2:** Open a terminal (Command Prompt or PowerShell) and go to your project folder:
```powershell
cd c:\Users\hp\Desktop\mini_project
```

**Step 3:** Run the Streamlit web app:
```powershell
streamlit run app\app.py
```
This will open up a website in your browser where you can test your very own Traffic Sign Recognizer! 🎉
