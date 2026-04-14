import pickle
import streamlit as st
import nltk
import re
import PyPDF2
import docx
import time

nltk.download('punkt')
nltk.download('stopwords')

svc_model = pickle.load(open('clf.pkl', 'rb'))
tfidf = pickle.load(open('tfidf.pkl', 'rb'))
le = pickle.load(open('encoder.pkl', 'rb'))

def cleanResume(txt):
    cleanText = re.sub('http\\S+\\s', ' ', txt)
    cleanText = re.sub('RT|cc', ' ', cleanText)
    cleanText = re.sub('#\\S+\\s', ' ', cleanText)
    cleanText = re.sub('@\\S+', ' ', cleanText)
    cleanText = re.sub('[%s]' % re.escape("""!"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"""), ' ', cleanText)
    cleanText = re.sub(r'[^\\x00-\\x7f]', ' ', cleanText)
    cleanText = re.sub('\\s+', ' ', cleanText)
    return cleanText

def extract_text_from_pdf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ''
    for page in pdf_reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text
    return text

def extract_text_from_docx(file):
    doc = docx.Document(file)
    text = ''
    for para in doc.paragraphs:
        text += para.text + '\n'
    return text

def extract_text_from_txt(file):
    try:
        text = file.read().decode('utf-8')
    except:
        text = file.read().decode('latin-1')
    return text

def handle_file_upload(uploaded_file):
    file_extension = uploaded_file.name.split('.')[-1].lower()

    if file_extension == 'pdf':
        text = extract_text_from_pdf(uploaded_file)

    elif file_extension == 'docx':
        text = extract_text_from_docx(uploaded_file)

    elif file_extension == 'txt':
        text = extract_text_from_txt(uploaded_file)

    else:
        raise ValueError("Unsupported file type. Please upload a PDF, DOCX, or TXT file.")
    return text

def predict_category(resume_text):

    cleaned_text = cleanResume(resume_text)

    vectorized_text = tfidf.transform([cleaned_text]).toarray()

    prediction = svc_model.predict(vectorized_text)

    category = le.inverse_transform(prediction)

    return category[0]

def main():

    # Run loader only once
    if "app_loaded" not in st.session_state:

        loader = st.empty()

        loader.markdown("""
        <style>
        .loader-container{
            display:flex;
            justify-content:center;
            align-items:center;
            height:90vh;
            flex-direction:column;
            font-family:sans-serif;
        }

        .loader{
            border:8px solid #f3f3f3;
            border-top:8px solid red;
            border-radius:50%;
            width:70px;
            height:70px;
            animation:spin 1s linear infinite;
        }

        @keyframes spin{
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }

        .loading-text{
            margin-top:20px;
            font-size:22px;
            font-weight:bold;
        }
        </style>

        <div class="loader-container">
            <div class="loader"></div>
            <div class="loading-text">Loading Resume Screening AI...</div>
        </div>
        """, unsafe_allow_html=True)

        time.sleep(3)

        loader.empty()

        st.session_state.app_loaded = True

    st.set_page_config(page_title="Resume Category Predictor", page_icon="📄",layout="wide")

    st.title("📄 Resume Screening App")
    st.write("Upload a resume in PDF, TXT, or DOCX format and get the predicted job category.")

    uploaded_file = st.file_uploader(
        "Upload Resume",type=["pdf", "docx", "txt"])

    st.markdown("""
    <style>
    div.stButton > button:first-child {
        background-color: red;
        color: white;
        font-size: 18px;
        font-weight: bold;
        border-radius: 10px;
        padding: 10px 24px;
    }
    div.stButton > button:first-child:hover {
        background-color: darkred;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

    if uploaded_file is not None:

        try:
            resume_text = handle_file_upload(uploaded_file)
            st.success("Successfully extracted the text from the uploaded resume!")

            if st.button("Predict Category"):
                st.subheader("Predicted Job Category")

                category = predict_category(resume_text)

                st.success(f"The predicted category of the uploaded resume is: **{category}**")

        except Exception as e:
            st.error(f"Error processing file: {str(e)}")

if __name__ == "__main__":
    main()
