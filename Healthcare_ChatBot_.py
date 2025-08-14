#Introducing our Healthcare Chatbot Support System!
#Healthcare at Your Fingertips

# Importing the libraries
from tkinter import *
from tkinter import messagebox
import os
import webbrowser

import numpy as np
import pandas as pd



class HyperlinkManager:

    def __init__(self, text):

        self.text = text

        self.text.tag_config("hyper", foreground="blue", underline=1)

        self.text.tag_bind("hyper", "<Enter>", self._enter)
        self.text.tag_bind("hyper", "<Leave>", self._leave)
        self.text.tag_bind("hyper", "<Button-1>", self._click)

        self.reset()

    def reset(self):
        self.links = {}

    def add(self, action):
        # add an action to the manager.  returns tags to use in
        # associated text widget
        tag = "hyper-%d" % len(self.links)
        self.links[tag] = action
        return "hyper", tag

    def _enter(self, event):
        self.text.config(cursor="hand2")

    def _leave(self, event):
        self.text.config(cursor="")

    def _click(self, event):
        for tag in self.text.tag_names(CURRENT):
            if tag[:6] == "hyper-":
                self.links[tag]()
                return

# Importing the dataset
training_dataset = pd.read_csv('Training.csv')
test_dataset = pd.read_csv('Testing.csv')

# Slicing and Dicing the dataset to separate features from predictions
X = training_dataset.iloc[:, 0:132].values
Y = training_dataset.iloc[:, -1].values

# Dimensionality Reduction for removing redundancies
dimensionality_reduction = training_dataset.groupby(training_dataset['prognosis']).max()

# Encoding String values to integer constants
from sklearn.preprocessing import LabelEncoder
labelencoder = LabelEncoder()
y = labelencoder.fit_transform(Y)

# Splitting the dataset into training set and test set
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 1, random_state = 0)

# Implementing the Decision Tree Classifier
from sklearn.tree import DecisionTreeClassifier
classifier = DecisionTreeClassifier()
classifier.fit(X_train, y_train)

# Saving the information of columns
cols     = training_dataset.columns
cols     = cols[:-1]


# Checking the Important features
importances = classifier.feature_importances_
indices = np.argsort(importances)[::-1]
features = cols


from sklearn.tree import _tree

def print_disease(node):

        node = node[0]

        val  = node.nonzero() 

        disease = labelencoder.inverse_transform(val[0])
        return disease
    
    
 # Define medicine information for each diagnosed disease
medicine_info = {
    'Fungal Infection': ['Clotrimazole', 'Fluconazole', 'Terbinafine'],
    'Allergy': ['Loratadine (Claritin)', 'Cetirizine (Zyrtec)', 'Diphenhydramine (Benadryl)'],
    'GERD': ['Omeprazole (Prilosec)', 'Esomeprazole (Nexium)', 'Ranitidine (Zantac)'],
    'Chronic Cholestasis': ['Ursodeoxycholic acid (Urso)', 'Rifampicin', 'Cholestyramine'],
    'Drug Reaction': ['Antihistamines', 'Corticosteroids', 'Epinephrine'],
    'Peptic Ulcer Disease': ['Proton Pump Inhibitors (PPIs)', 'Histamine H2-receptor antagonists', 'Antacids'],
    'AIDS': ['Antiretroviral therapy (ART)', 'Preventive medication for opportunistic infections', 'Protease inhibitors'],
    'Diabetes': ['Insulin', 'Metformin', 'Sulfonylureas'],
    'Gastroenteritis': ['Oral rehydration solutions', 'Antibiotics (if bacterial)', 'Antiemetics'],
    'Bronchial Asthma': ['Inhaled corticosteroids', 'Bronchodilators', 'Leukotriene modifiers'],
    'Migraine': ['Triptans', 'NSAIDs (Nonsteroidal anti-inflammatory drugs)', 'Ergotamine'],
    'Cervical spondylosis': ['NSAIDs', 'Muscle relaxants', 'Physical therapy'],
    'Paralysis (brain hemorrhage)': ['Physiotherapy', 'Speech therapy', 'Occupational therapy'],
    'Jaundice': ['Supportive care', 'Ursodeoxycholic acid', 'Liver transplant (in severe cases)'],
    'Malaria': ['Antimalarial drugs (e.g., Chloroquine, Artemisinin-based combination therapy)', 'Quinine', 'Primaquine'],
    'Chicken pox': ['Antiviral medications (e.g., Acyclovir)', 'Pain relievers (e.g., Acetaminophen)', 'Antihistamines'],
    'Dengue': ['Fluid replacement therapy', 'Pain relievers (e.g., Acetaminophen)', 'Rest'],
    'Typhoid': ['Antibiotics (e.g., Ciprofloxacin, Azithromycin)', 'Fluid replacement therapy', 'Proper hygiene'],
    'Hepatitis A': ['Rest', 'Supportive care', 'Vaccination (for prevention)'],
    'Hepatitis B': ['Antiviral medications (e.g., Entecavir, Tenofovir)', 'Interferon-alpha therapy', 'Liver transplant (in severe cases)'],
    'Hepatitis C': ['Direct-acting antiviral agents (e.g., Sofosbuvir, Ledipasvir)', 'Interferon-alpha therapy', 'Liver transplant (in severe cases)'],
    'Hepatitis D': ['Treatment for underlying hepatitis B infection', 'Interferon-alpha therapy'],
    'Hepatitis E': ['Rest', 'Supportive care', 'Hydration therapy'],
    'Dimorphic hemorrhoids (piles)': ['Fiber supplements', 'Topical treatments (e.g., Hydrocortisone cream)', 'Sitz baths'],
    'Heart attack': ['Aspirin', 'Thrombolytics', 'Beta blockers'],
    'Varicose veins': ['Compression stockings', 'Sclerotherapy', 'Laser therapy'],
    'Hypothyroidism': ['Levothyroxine', 'Iodine supplements', 'Dietary changes'],
    'Hyperthyroidism': ['Antithyroid medications (e.g., Methimazole, Propylthiouracil)', 'Radioactive iodine therapy', 'Surgery'],
    'Hypoglycemia': ['Glucose tablets or gel', 'Glucagon injection', 'Fast-acting carbohydrates'],
    'Osteoarthritis': ['Pain relievers (e.g., Acetaminophen, NSAIDs)', 'Corticosteroid injections', 'Physical therapy'],
    'Arthritis': ['NSAIDs', 'Disease-modifying antirheumatic drugs (DMARDs)', 'Biologic response modifiers'],
    'Paroxysmal Positional Vertigo (Vertigo)': ['Epley maneuver', 'Canalith repositioning procedure', 'Vestibular rehabilitation exercises'],
    'Acne': ['Topical retinoids', 'Benzoyl peroxide', 'Topical antibiotics'],
    'Urinary tract infection': ['Antibiotics (e.g., Nitrofurantoin, Ciprofloxacin)', 'Drinking plenty of water', 'Pain relievers (e.g., Phenazopyridine)'],
    'Psoriasis': ['Topical corticosteroids', 'Calcineurin inhibitors', 'UV light therapy'],
    'Impetigo': ['Antibacterial creams or ointments (e.g., Mupirocin)', 'Oral antibiotics (e.g., Cephalexin, Clindamycin)', 'Good hygiene practices']
}


def recurse(node, depth):
            global val,ans
            global tree_,feature_name,symptoms_present
            indent = "  " * depth
            if tree_.feature[node] != _tree.TREE_UNDEFINED:
                name = feature_name[node]
                threshold = tree_.threshold[node]
                yield name + " ?"
                ans = ans.lower()
                if ans == 'yes':
                    val = 1
                else:
                    val = 0
                if  val <= threshold:
                    yield from recurse(tree_.children_left[node], depth + 1)
                else:
                    symptoms_present.append(name)
                    yield from recurse(tree_.children_right[node], depth + 1)
            else:
                strData=""
                present_disease = print_disease(tree_.value[node])

                strData="You may have :" +  str(present_disease)
               
                QuestionDigonosis.objRef.txtDigonosis.insert(END,str(strData)+'\n')                  
                
                red_cols = dimensionality_reduction.columns 
                symptoms_given = red_cols[dimensionality_reduction.loc[present_disease].values[0].nonzero()]

                strData="symptoms present:  " + str(list(symptoms_present))
                QuestionDigonosis.objRef.txtDigonosis.insert(END,str(strData)+'\n')                  

                strData="symptoms given: "  +  str(list(symptoms_given))
                QuestionDigonosis.objRef.txtDigonosis.insert(END,str(strData)+'\n')                  
                confidence_level = (1.0*len(symptoms_present))/len(symptoms_given)

                # strData="confidence level is: " + str(confidence_level)
                # QuestionDigonosis.objRef.txtDigonosis.insert(END,str(strData)+'\n')                  

                strData='The model suggests:'
                QuestionDigonosis.objRef.txtDigonosis.insert(END,str(strData)+'\n')                  
                row = doctors[doctors['disease'] == present_disease[0]]

                strData='Consult '+ str(row['name'].values)
                QuestionDigonosis.objRef.txtDigonosis.insert(END,str(strData)+'\n')                  

                hyperlink = HyperlinkManager(QuestionDigonosis.objRef.txtDigonosis)
                strData='Visit '+ str(row['link'].values[0])
                def click1():
                    webbrowser.open_new(str(row['link'].values[0]))
                QuestionDigonosis.objRef.txtDigonosis.insert(INSERT, strData, hyperlink.add(click1))
                QuestionDigonosis.objRef.txtDigonosis.insert(END, '\n')

            if present_disease[0] in medicine_info:
              prescribed_medicines = medicine_info[present_disease[0]]
              strData = "Prescribed medicines: " + ', '.join(prescribed_medicines)
              QuestionDigonosis.objRef.txtDigonosis.insert(END, strData + '\n')

            yield strData
        
def tree_to_code(tree, feature_names):
        global tree_,feature_name,symptoms_present
        tree_ = tree.tree_
        feature_name = [
            feature_names[i] if i != _tree.TREE_UNDEFINED else "undefined!"
            for i in tree_.feature
        ]
        symptoms_present = []   
    

def execute_bot():   
    tree_to_code(classifier,cols)



doc_dataset = pd.read_csv('doctors_dataset.csv', names = ['Name', 'Description'])


diseases = dimensionality_reduction.index
diseases = pd.DataFrame(diseases)

doctors = pd.DataFrame()
doctors['name'] = np.nan
doctors['link'] = np.nan
doctors['disease'] = np.nan

doctors['disease'] = diseases['prognosis']


doctors['name'] = doc_dataset['Name']
doctors['link'] = doc_dataset['Description']

record = doctors[doctors['disease'] == 'AIDS']
record['name']
record['link']

#execute_bot()


class QuestionDigonosis(Frame):
    objIter=None
    objRef=None
    def __init__(self,master=None):
        master.title("Welcome to Healthcare Chatbot")
        master.geometry("700x400")
        # root.iconbitmap("")
        master.state("z")
        master.minsize(700,350)
        QuestionDigonosis.objRef=self
        super().__init__(master=master)
        self["bg"]="gray15"
        self.createWidget()
        self.iterObj=None
        self.configure(width=900, height=350)
        self.pack(expand=True)
        
    def createWidget(self):
        self.lblQuestion = Button(self, text="Question", width=23, height=2,bg='brown4',fg='white', font="bold",borderwidth=15)
        self.lblQuestion.grid(row=0, column=0, rowspan=4)
        
        self.lblDigonosis = Button(self, text="Digonosis",width=23,height=2,bg="dark goldenrod",fg="white",font="bold",borderwidth=15)
        self.lblDigonosis.grid(row=5, column=0,sticky="n",pady=25)

        self.txtQuestion = Text(self, width=100,height=4, font=("Times New Roman",15))
        self.txtQuestion.grid(row=0, column=1,rowspan=4,columnspan=20)

        self.varDiagonosis=StringVar()
        self.txtDigonosis =Text(self, width=100,height=14, font=("Times New Roman",15))
        self.txtDigonosis.grid(row=4, column=1,columnspan=20,rowspan=20,pady=5)
        
        self.btnNo=Button(self,text="No",width=23,height=2,bg="orange red3", command=self.btnNo_Click,fg="white",font="bold",borderwidth=15)
        self.btnNo.grid(row=25,column=0)
        
        self.btnYes = Button(self, text="Yes",width=23,height=2,bg="blue", command=self.btnYes_Click,fg="white",font="bold",borderwidth=15)
        self.btnYes.grid(row=25, column=1,columnspan=20,sticky="e")

        self.btnClear = Button(self, text="Clear",width=23,height=2,bg='gold3',fg='white',font="bold",borderwidth=15,command=self.btnClear_Click)
        self.btnClear.grid(row=28, column=0,pady=30)
       
        self.btnStart = Button(self, text="Start",width=23,height=2,bg='dark green',fg='white',font="bold",borderwidth=15,command=self.btnStart_Click)
        self.btnStart.grid(row=28, column=1,columnspan=20,sticky="e")
        
        
    def btnNo_Click(self):
        global val,ans
        global val,ans
        ans='no'
        str1=QuestionDigonosis.objIter.__next__()
        self.txtQuestion.delete(0.0,END)
        self.txtQuestion.insert(END,str1+"\n")
        
    def btnYes_Click(self):
        global val,ans
        ans='yes'
        self.txtDigonosis.delete(0.0,END)
        str1=QuestionDigonosis.objIter.__next__()
        
        
    def btnClear_Click(self):
        self.txtDigonosis.delete(0.0,END)
        self.txtQuestion.delete(0.0,END)
    def btnStart_Click(self):
        execute_bot()
        self.txtDigonosis.delete(0.0,END)
        self.txtQuestion.delete(0.0,END)
        self.txtDigonosis.insert(END,"Please Click on Yes or No for the Above symptoms in Question")                  
        QuestionDigonosis.objIter=recurse(0, 1)
        str1=QuestionDigonosis.objIter.__next__()
        self.txtQuestion.insert(END,str1+"\n")


class MainForm(Frame):
    main_Root = None
    def destroyPackWidget(self, parent):
        for e in parent.pack_slaves():
            e.destroy()
    def __init__(self, master=None):
        MainForm.main_Root = master
        super().__init__(master=master)
        master.geometry("700x400")
        master.title("Account Login")
        self.createWidget()
    def createWidget(self):
        self.lblMsg=Button(self, text="Say Hello to Health:Introducing Our AI-Powered Healthcare Chatbot for Seamless Care!", bg="brown4",fg="white",width="70", height="2", font=("Times New Roman", 25))
        self.lblMsg.pack(pady=(10,0))
        #Login image
        self.image = PhotoImage(file="chatbot.png")
        self.imageButton = Button(self, image=self.image, bg="dodger blue", width=700, height=300,borderwidth=15)
        self.imageButton.image = self.image  
        self.imageButton.pack(pady=(15,0))
        self.lblMsg=Button(self, text="Select Your Choice", bg="gold", width="50", height="2", font=("Times New Roman", 25))
        self.lblMsg.pack(pady=(10,0))
        
        #Login Button
       
        self.btnLogin=Button(self,text="Login", height="2", width="25",bg='dark green',fg='white',borderwidth=15, command=self.lblLogin_Click,font=("bold"))
        self.btnLogin.pack(pady=15)
        
        #Register Button
        self.btnRegister=Button(self, text="Register", height="2", width="25",bg='chocolate3',fg='white',borderwidth=15, command=self.btnRegister_Click,font="bold")
        self.btnRegister.pack(pady=(0,15))
    def lblLogin_Click(self):
        self.destroyPackWidget(MainForm.main_Root)
        frmLogin=Login(MainForm.main_Root)
        frmLogin.pack()
    def btnRegister_Click(self):
        self.destroyPackWidget(MainForm.main_Root)
        frmSignUp = SignUp(MainForm.main_Root)
        frmSignUp.pack()
class Login(Frame):
    main_Root=None
    def destroyPackWidget(self,parent):
        for e in parent.pack_slaves():
            e.destroy()
    def __init__(self, master=None):
        Login.main_Root=master
        super().__init__(master=master)
        master.title("Login")
        master.geometry("700x400")
        self.createWidget()
    def createWidget(self):
        self.lblMsg=Button(self, text="Meet Our Chatbot Companion for instant Health Insights and Support!",bg="dark orange",fg="black",width=70,height=2,font=("Times New Roman",25))
        self.lblMsg.pack(pady=(10,0))
        #After Login image
        self.image = PhotoImage(file="After Login image.png")
        self.imageButton = Button(self, image=self.image, bg="dark orange", width=700, height=280,borderwidth=15)
        self.imageButton.image = self.image  
        self.imageButton.pack(pady=(15,0))
        self.lblMsg=Button(self, text="Please Enter details below to login",bg="saddle brown",fg="white",width=50,height=2,font=("Times New Roman",25))
        self.lblMsg.pack(pady=(10,0))
        self.username=Label(self, text="Username * ",width=30,height=1,font="bold" )
        self.username.pack(pady=10)
        self.username_verify = StringVar()
        self.username_login_entry = Entry(self, textvariable=self.username_verify)
        self.username_login_entry.pack()
        self.password=Label(self, text="Password * ",width=30,height=1,font="bold")
        self.password.pack(pady=10)
        self.password_verify = StringVar()
        self.password_login_entry = Entry(self, textvariable=self.password_verify, show='*')
        self.password_login_entry.pack()
        self.btnLogin=Button(self, text="Login", width=25,height=2, bg='cyan',fg='black',borderwidth=15,command=self.btnLogin_Click,font=("bold",15))
        self.btnLogin.pack(pady=10)
    def btnLogin_Click(self):
        username1 = self.username_login_entry.get()
        password1 = self.password_login_entry.get()

        list_of_files = os.listdir()
        if username1 in list_of_files:
            file1 = open(username1, "r")
            verify = file1.read().splitlines()
            if password1 in verify:
                messagebox.showinfo("Sucess","Login Sucessful")
                self.destroyPackWidget(Login.main_Root)
                frmQuestion = QuestionDigonosis(Login.main_Root)
                frmQuestion.pack()
            else:
                messagebox.showinfo("Failure", "Login Details are wrong try again")
        else:
            messagebox.showinfo("Failure", "User not found try from another user\n or sign up for new user")
class SignUp(Frame):
    main_Root=None
    def destroyPackWidget(self,parent):
        for e in parent.pack_slaves():
            e.destroy()
    def __init__(self, master=None):
        SignUp.main_Root=master
        master.title("Register")
        super().__init__(master=master)
        master.title("Register")
        master.geometry("700x400")
        self.createWidget()
    def createWidget(self):
        self.lblMsg=Button(self, text="AI Health Chatbot Offers Personalized Medical guidance Anytime,Anywhere!", bg="red2",fg="white",width=70,height=2,font=("Times New Roman",25))
        self.lblMsg.pack(pady=(10,0))
        #Register image
        self.image = PhotoImage(file="Register image.png")
        self.imageButton = Button(self, image=self.image, bg="red3", width=800, height=280,borderwidth=15)
        self.imageButton.image = self.image  
        self.imageButton.pack(pady=(5,0))
        self.lblMsg=Button(self, text="Please Enter details below", bg="green4",fg="white",width=50,height=2,font=("Times New Roman",25))
        self.lblMsg.pack(pady=(10,0))
        self.username_lable = Label(self, text="Username * ",width=25,height=1,font="bold")
        self.username_lable.pack(pady=(10.0))
        self.username = StringVar()
        self.username_entry = Entry(self, textvariable=self.username)
        self.username_entry.pack()

        self.password_lable = Label(self, text="Password * ",width=25,height=1,font="bold")
        self.password_lable.pack(pady=(10,0))
        self.password = StringVar()
        self.password_entry = Entry(self, textvariable=self.password, show='*')
        self.password_entry.pack()
        self.btnRegister=Button(self, text="Register", width=25, height=2, bg="yellow",fg="black",font="bold", borderwidth=15,command=self.register_user)
        self.btnRegister.pack(pady=15)
    def register_user(self):

 
        
        file = open(self.username_entry.get(), "w")
        file.write(self.username_entry.get() + "\n")
        file.write(self.password_entry.get())
        file.close()
        self.destroyPackWidget(SignUp.main_Root)
        self.lblSucess=Button(root, text="Registration Success", fg="blue",width=50,height=2, font=("bold", 11))
        self.lblSucess.pack(pady=30)
        self.btnSucess=Button(root, text="Click Here to proceed", bg="goldenrod3",fg='white',width=70,height=2,font="bold",command=self.btnSucess_Click)
        self.btnSucess.pack(pady=30)
    def btnSucess_Click(self):

        self.destroyPackWidget(SignUp.main_Root)
        frmQuestion = QuestionDigonosis(SignUp.main_Root)

        frmQuestion.pack() 
        
root = Tk()
frmMainForm=MainForm(root)
frmMainForm.pack()
root.mainloop()


