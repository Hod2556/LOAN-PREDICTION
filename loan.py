import pandas as pd
import streamlit as st 
import pickle 

filename = "SVC for loan.sav"
model = pickle.load(open(filename, 'rb'))


st.title('Loan Application Prediction App')
st.subheader('This App takes in some details to predict')
st.subheader('Developed by Oladapo Opeyemi @ Ultimate IT Concept')


def user_input():
    Age = st.slider('Applicant Age', 18, 120)
    AnnualIncome = st.slider('Annual Income in Naira', 1000,10000000)
    CreditScore = st.selectbox('Credit Score, HINT 0 for Low, and 1 for High', options=[0,1], index=1)
    EmploymentStatus = st.selectbox('Employment Status, HINT 0 for Unemployed, 1 for Employed, and 2 for SelfEmployed', options=[0,1,2], index=1)
    EducationLevel = st.selectbox('Educational Level, HINT 0 for None, 1 for Secondary, and 2 for Tertiary', options=[0,1,2], index=1)
    Experience = st.slider('Work Experience', 1,35)
    LoanAmount = st.number_input('Enter Loan Amount', step=1)
    LoanDuration = st.slider('Loan Duration in Months', 1,100)
    MaritalStatus = st.selectbox('Marital Status, HINT 0 for Single, 1 for Married', options=[0,1], index=1)
    NumberOfDependents = st.slider('Number of Dependants', 0,15)
    HomeOwnershipStatus = st.selectbox('Home Ownership status, HINT 0 for Rent, 1 for Owned, and 2 for Mortgage', options=[0,1,2], index=1)
    MonthlyDebtPayments = st.number_input('Monthly Debt Payments', step=1)
    CreditCardUtilizationRate = st.number_input('Credit Score Utilization Rate', min_value=0, max_value=1)
    NumberOfOpenCreditLines = st.number_input('Number of Active Credit account', step=1)
    NumberOfCreditInquiries = st.number_input('Times Applicant’s Credit history was checked recently', step=1)
    DebtToIncomeRatio = st.number_input('Debt To Income Ratio', min_value=0, max_value=5)
    BankruptcyHistory = st.selectbox('Bankruptcy History, HINT 0 for No Bankruptcy History, and 1 for Yes', options=[0,1], index=1)
    LoanPurpose = st.selectbox('Loan Purpose, HINT 0 for Education, 1 for Car, 2 for Home, and 3 for Medical', options=[0,1,2,3], index=1)
    PreviousLoanDefaults = st.number_input('Previous Loan Defaults', step=1)
    PaymentHistory = st.selectbox('Loan Payment history, HINT 0 for Poor, and 1 for Good', options=[0,1], index=1)
    LengthOfCreditHistory = st.slider('Years of Credit History', 1,20)
    SavingsAccountBalance = st.number_input('Savings Account Balance', step=1)
    CheckingAccountBalance = st.number_input('Checking/Current Account Balance', step=1)
    TotalAssets = st.number_input('Total Assets of the Applicant', step=1)
    TotalLiabilities = st.number_input('Total Liabilities', step=1)
    MonthlyIncome = st.number_input('Monthly Income', step=1)
    UtilityBillsPaymentHistory = st.number_input('Utility Bill Paymnet History', step=1)
    JobTenure = st.number_input('Years in Current Job', step=1)
    NetWorth = st.number_input('Net Worth', step=1)
    BaseInterestRate = st.number_input('Base Interest Rate', step=1)
    InterestRate = st.number_input('Interest Rate', step=1)
    MonthlyLoanPayment = st.number_input('Monthly Loan Repayment', step=1)
    TotalDebtToIncomeRatio = st.number_input('Total Debt To Income Ratio', step=1)
    RiskScore = st.number_input('Risk Score', step=1)
    
    data={'Age':Age,
         'AnnualIncome':AnnualIncome,
         'CreditScore':CreditScore,
         'EmploymentStatus':EmploymentStatus,
         'EducationLevel':EducationLevel,
         'Experience':Experience,
         'LoanAmount':LoanAmount,
         'LoanDuration':LoanDuration,
         'MaritalStatus':MaritalStatus,
         'NumberOfDependents':NumberOfDependents,
         'HomeOwnershipStatus':HomeOwnershipStatus,
         'MonthlyDebtPayments':MonthlyDebtPayments,
         'CreditCardUtilizationRate':CreditCardUtilizationRate,
         'NumberOfOpenCreditLines':NumberOfOpenCreditLines,
         'NumberOfCreditInquiries':NumberOfCreditInquiries,
         'DebtToIncomeRatio':DebtToIncomeRatio,
         'BankruptcyHistory':BankruptcyHistory,
         'LoanPurpose':LoanPurpose,
         'PreviousLoanDefaults':PreviousLoanDefaults,
         'LengthOfCreditHistory':LengthOfCreditHistory,
         'PaymentHistory':PaymentHistory,
         'SavingsAccountBalance':SavingsAccountBalance,
         'CheckingAccountBalance':CheckingAccountBalance,
         'TotalAssets':TotalAssets,
         'TotalLiabilities':TotalLiabilities,
         'MonthlyIncome':MonthlyIncome,
         'UtilityBillsPaymentHistory':UtilityBillsPaymentHistory,
         'JobTenure':JobTenure,
         'NetWorth':NetWorth,
         'BaseInterestRate':BaseInterestRate,
         'InterestRate':InterestRate,
         'MonthlyLoanPayment':MonthlyLoanPayment,
         'TotalDebtToIncomeRatio':TotalDebtToIncomeRatio,
         'RiskScore':RiskScore
         
         
        }
    features = pd.DataFrame(data, index=[0])  #- convert the dictionary to dataframe
    
    return features

df = user_input()



def prediction():
    predict = model.predict(df)
    result = ''
    if predict == 0:
        result = 'Negative Result'
    else:
        result= 'Positive Result'
    return result


submit = st.button('Get prediction')
result = prediction()
if submit:
    st.success('Thank you for filling the form. It is a  {}'.format(result))

