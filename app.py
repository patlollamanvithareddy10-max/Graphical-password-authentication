import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import json
import os


DATA_FILE = "users.txt"
TOLERANCE = 25


class GraphicalPasswordApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Graphical Password Authentication System")
        self.root.geometry("700x600")

        self.image = None
        self.photo = None
        self.points = []
        self.mode = ""

        self.username = tk.StringVar()

        tk.Label(
            root,
            text="Graphical Password Authentication",
            font=("Arial", 18, "bold")
        ).pack(pady=10)

        tk.Label(root, text="Username").pack()

        tk.Entry(root, textvariable=self.username).pack(pady=5)

        tk.Button(
            root,
            text="Register",
            width=20,
            command=self.register
        ).pack(pady=10)

        tk.Button(
            root,
            text="Login",
            width=20,
            command=self.login
        ).pack(pady=10)

        self.canvas = tk.Canvas(
            root,
            width=500,
            height=350,
            bg="gray"
        )

        self.canvas.pack(pady=20)

        self.canvas.bind(
            "<Button-1>",
            self.select_point
        )


    def load_image(self):

        path = "sample.jpg"

        if os.path.exists(path):

            img = Image.open(path)

            img = img.resize((500,350))

            self.image = img

            self.photo = ImageTk.PhotoImage(img)

            self.canvas.create_image(
                0,0,
                anchor=tk.NW,
                image=self.photo
            )

        else:
            messagebox.showerror(
                "Error",
                "sample.jpg not found in project folder"
            )


    def register(self):

        self.mode = "register"

        self.points = []

        if self.username.get()=="":
            messagebox.showerror(
                "Error",
                "Enter username"
            )
            return


        self.load_image()

        messagebox.showinfo(
            "Register",
            "Click 3 points on image to create password"
        )


    def select_point(self,event):

        if self.mode=="":

            return


        x = event.x
        y = event.y


        self.points.append(
            (x,y)
        )


        self.canvas.create_oval(
            x-5,
            y-5,
            x+5,
            y+5,
            fill="red"
        )


        if len(self.points)==3:

            if self.mode=="register":

                self.save_password()

            elif self.mode=="login":

                self.check_password()



    def save_password(self):

        user = self.username.get()


        data = {}

        if os.path.exists(DATA_FILE):

            with open(DATA_FILE,"r") as f:
                data=json.load(f)


        data[user]=self.points


        with open(DATA_FILE,"w") as f:
            json.dump(data,f)


        messagebox.showinfo(
            "Success",
            "Password saved successfully"
        )


        self.mode=""


    def login(self):

        self.mode="login"

        self.points=[]


        if self.username.get()=="":
            messagebox.showerror(
                "Error",
                "Enter username"
            )
            return


        self.load_image()


        messagebox.showinfo(
            "Login",
            "Click your saved points"
        )


    def check_password(self):

        user=self.username.get()


        if not os.path.exists(DATA_FILE):

            messagebox.showerror(
                "Error",
                "No users found"
            )
            return


        with open(DATA_FILE,"r") as f:

            data=json.load(f)


        if user not in data:

            messagebox.showerror(
                "Error",
                "User not registered"
            )

            return



        saved=data[user]


        match=True


        for p1,p2 in zip(
            saved,
            self.points
        ):

            if (
                abs(p1[0]-p2[0])>TOLERANCE
                or
                abs(p1[1]-p2[1])>TOLERANCE
            ):
                match=False


        if match:

            messagebox.showinfo(
                "Login",
                "Authentication Successful"
            )

        else:

            messagebox.showerror(
                "Login",
                "Authentication Failed"
            )


        self.mode=""



root=tk.Tk()

app=GraphicalPasswordApp(root)

root.mainloop()