import streamlit as st
import pickle as pkl
import pandas as pd

model=pkl.load(open("model.pkl","rb"))
Transformer=pkl.load(open("Transformer_.pkl","rb"))
enc=pkl.load(open("enc.pkl",'rb'))


st.title("Loan Approval Prediction Model")

tab1,tab2=st.tabs(['Load Approval Prediction Form',"Loan Approval Prediction Model Via Upload"])

# residentialassetsvalue	commercialassetsvalue	luxuryassetsvalue	bankassetvalue	

# inputs
with tab1:
    numDepend=st.number_input("Enter number of dependents")
    edu=st.text_input("Enter Level of Education")
    emploStatus=st.text_input("Self employed?")
    incomeAnnum=st.number_input("Annual Income")
    loanAmount=st.number_input("Loan Amount")
    resValue=st.number_input("Residential Asset Value")
    commValue=st.number_input("Commercial Asset Value")
    luxValue=st.number_input("Luxury Asset Value")
    bankVal=st.number_input("Bank Value")
    button=st.button("Predict")

    if button:
        if numDepend<=0 or numDepend=="":
            st.error("Enter Valid number of dependent")
        elif edu.isnumeric() or edu=="":
            st.error("Enter Education Level")
        elif emploStatus.isnumeric() or emploStatus=="":
            st.error("Enter Valid Employemnt Status")
        elif incomeAnnum<=0 or incomeAnnum=="":
            st.error("Enter valid annual amount")
        elif loanAmount<=0 or loanAmount=="":
            st.error("Enter Valid loan Amount")
        elif resValue<=0 or resValue=="":
            st.error("Enter Valid Residentail Asset Value")
        elif commValue<=0 or commValue=="":
            st.error("Enter valid commercial asset value")
        elif luxValue<=0 or luxValue=="":
            st.error("Enter valid Luxury Asset Value")
        elif bankVal<=0 or bankVal=="":
            st.error("Enter Bank Asset Value")
        else:
            data=pd.DataFrame(

                {
                    "noofdependents":[numDepend],
                    "education":[edu],
                    "selfemployed":[emploStatus],
                    "incomeannum":[incomeAnnum],
                    "loanamount":[loanAmount],
                    "residentialassetsvalue":[resValue],
                    "commercialassetsvalue":[commValue],
                    "luxuryassetsvalue":[luxValue],
                    "bankassetvalue":[bankVal]


                }
            )
            data['education']=data['education'].map({"Graduate":1,"Not Graduate":0})
            data['selfemployed']=data['selfemployed'].map({"Yes":1,"No":0})


            TransformData=Transformer.transform(data)
            prediction=model.predict(TransformData)
        
            data['Prediction']=prediction
            prediction=enc.inverse_transform(prediction)

            st.write(data)
with tab2:
    file=st.file_uploader("Upload File",type="csv")
    buttonFile=st.button("Predict Loan Status")
    if buttonFile:
        if not file:
            st.error("Upload File")
        else:
            fileData=pd.read_csv(file)
            fileData.columns=fileData.columns.str.replace("_","").str.strip()
            # for cols in fileData
            TransformFile=Transformer.transform(fileData)
            predictFile=model.predict(TransformFile)
            fileData['Predicted']=predictFile
            fileData['Predicted']=enc.inverse_transform(fileData['Predicted'])
            st.write(fileData)