# Module multifactorgui.py
# Includes new methods for activity 2.1.5


import tkinter as tk
import tkinter.messagebox as mb




# MultiFactorAuth is a class with three frames:
#    an authentication (username/password) frame
#    a multi-factor authentication (information factor) frame
#    the restricted application frame
# Users must pass all authentication steps to access the restricted app




class MultiFactorAuth(tk.Tk):


    # authentication info
    username = ""
    password = ""
    security_question = ""
    answer = ""


    # save username and password
    def set_authentication(self, user_username="unknown", user_password="unknown"):
        self.username = user_username
        self.password = user_password


    # save security question/answer that the user wants to use
    def set_multiFactorAuthentication(self, user_question="unknown", user_answer="unknown"):
        self.security_question = user_question
        self.answer = user_answer


    # create an instance of this class with an authentication window
    def __init__(self):
        tk.Tk.__init__(self)


        self.set_authentication()
        print(self.username, self.password)


        # create authentication frame and place widgets in it
        self.frame_login = tk.Frame(self)
        self.title("Authenticate")
        self.frame_login.grid(row=0, column=0, sticky="news")


        self.lbl_username = tk.Label(self.frame_login, text="Username")
        self.lbl_username.pack(pady=5)
        self.ent_username = tk.Entry(self.frame_login, bd=3)
        self.ent_username.pack(pady=5)


        self.lbl_passwd = tk.Label(self.frame_login, text="Password")
        self.lbl_passwd.pack(pady=5)
        self.ent_password = tk.Entry(self.frame_login, show="*", bd=3)
        self.ent_password.pack(pady=5)


        self.btn_login = tk.Button(self.frame_login, text="LOG IN", command=self.authenticate)
        self.btn_login.pack(padx=175, pady=20)


        # show this authentication frame
        self.frame_login.tkraise()


    # get the authentication information and if authenticated,
    # create and show the multi-factor authentication frame
    def authenticate(self):
        student_username = self.ent_username.get()
        student_password = self.ent_password.get()


        if (student_username == self.username and student_password == self.password):
            # authenticated - create multi-factor authentication frame and widgets
            self.frame_auth = tk.Frame(self, bg="plum4")
            self.title("Multi-Factor Authenticate")
            self.frame_auth.grid(row=0, column=0, sticky="news")


            self.lbl_auth = tk.Label(self.frame_auth, text=self.security_question + "?", bg="plum4")
            self.lbl_auth.pack(pady=5)
            self.ent_auth = tk.Entry(self.frame_auth, show="*", bd=3)
            self.ent_auth.pack(pady=5)


            self.btn_auth = tk.Button(self.frame_auth, text="AUTHENTICATE", command=self.multiFactorAuthenticate)
            self.btn_auth.pack(pady=15)


            # show this authentication frame
            self.frame_auth.tkraise()


        else:
            mb.showinfo("Login failed", "Invalid username and/or password")


    # get the multi-factor authentication information and if authenticated,
    # create and show the restricted app
    def multiFactorAuthenticate(self):
        factor_info = self.ent_auth.get()


        if (factor_info == self.answer):
            # authenticated - create the restricted app
            self.frame_restrict = tk.Frame(self, bg="sienna2")
            self.title("Welcome to the Restricted Application")
            self.frame_restrict.grid(row=0, column=0, sticky="news")


            lbl_msg = tk.Label(self.frame_restrict, text="This is a restricted application.", bg="sienna2")
            lbl_msg.config(font=("Arial", 18))
            lbl_msg.pack(pady=15)


            lbl_auth = tk.Label(self.frame_restrict, text="Congratulations!\nYou have authenticated!", bg="sienna2")
            lbl_auth.pack(pady=30)


            # show this restricted app frame
            self.frame_restrict.tkraise()
        else:
            mb.showinfo("Authentication", "We're sorry, but our records do not match your entry.")


    # Reset
    def reset_authentication(self):
        student_username = self.ent_username.get()
        student_password = self.ent_password.get()


        if (student_username == self.username and student_password == self.password):
            # reset
            self.frame_reset = tk.Frame(self)
            self.title("RESET")
            self.frame_reset.grid(row=0, column=0, sticky='news')


            self.lbl_reset_username = tk.Label(self.frame_reset, text='RESET Username:')
            self.lbl_reset_username.pack(pady=5)
            self.ent_reset_username = tk.Entry(self.frame_reset, bd=3)
            self.ent_reset_username.pack(pady=5)


            self.lbl_reset_passwd = tk.Label(self.frame_reset, text='RESET Password:')
            self.lbl_reset_passwd.pack(pady=5)
            self.ent_reset_password = tk.Entry(self.frame_reset, show="*", bd=3)
            self.ent_reset_password.pack(pady=5)


            self.btn_reset_auth = tk.Button(self.frame_reset, text='SET new Username and Password', command=self.set_authentication_UI)
            self.btn_reset_auth.pack(pady=15)


            # show this frame
            self.frame_reset.tkraise()


        else:
            mb.showinfo('Login failed', 'Invalid username and/or password')


    # get current password
    def get_password(self):
        return self.password


    # FIXED: dynamically sizes the list based on actual username and password lengths
    # so it never runs out of space or overwrites characters
    def get_authentication_info(self):
        a = self.username
        b = self.password


        # size the list to exactly fit username + ":" separator + password
        total_length = len(a) + 1 + len(b)
        s1 = [None] * total_length


        # write username characters starting at index 0
        i = 0
        for c in a:
            s1[i] = c
            i += 1


        # place separator right after the last username character
        s1[i] = ":"
        i += 1


        # write password characters starting right after the separator
        for c in b:
            s1[i] = c
            i += 1


        # build the final formatted string
        s2 = "["
        for c in s1:
            if c is None:
                s2 = s2 + " "
            else:
                s2 = s2 + c
        s2 = s2 + "]"


        return s2

