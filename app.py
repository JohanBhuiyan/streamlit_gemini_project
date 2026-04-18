import streamlit as st
from api_calling import note_generator, audio_transcription, quiz_generator
from PIL import Image

#title
st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate Note Summary and Quizzes")
st.divider()


with st.sidebar:
    st.header("Controls")
    
    #images
    images = st.file_uploader("Upload the photos of your notes",
                              type=["jpg","jpeg","png"],
                              accept_multiple_files=True)
    
    #method 1
    pil_images = [Image.open(img) for img in images] 
    
    # #method 2:
    # pil_images = []
    # for img in images:
    #     pil_img = Image.open(img)
    #     pil_images.append(pil_img)
        
        
    if images:
        if len(images) > 3:
            st.error("Please upload at max 3 images")
        else:
            st.header("Uploaded Images")
            
            col = st.columns(len(images))
            for i,img in enumerate(images):
                 with col[i]:
                    st.image(img, caption=f"Image {i+1}")
    
    #difficulty level
    selected_option = st.selectbox("Enter the difficulty of your quiz",
                 options=["Easy", "Medium", "Hard"],
                 index = None)
    # if selected_option:
    #     st.markdown(f"You have selected **{selected_option}** difficulty level for your quiz")
    # else:
    #     st.warning("Please select a difficulty level for your quiz")
        
    #Button
    button_pressed = st.button("Click button to initiate AI", type="primary")
    
if button_pressed:
    if not images:
        st.error("Please upload at least one image")
    if not selected_option:
        st.error("Please select a difficulty level")
    
    if images and selected_option:
        
        #note
        with st.container(border=True):
            st.subheader("Your note")
            
            #the portion below will be replaced by API call
            with st.spinner("AI is writing notes for you"):
                generated_notes = note_generator(pil_images)
                st.markdown(generated_notes)
            
        #audio transcription
        with st.container(border=True):
            st.subheader("Audio Transcription")
            
            #the portion below will be replaced by API call
            with st.spinner("Generating Audio"):
                #filtering text
                generated_notes = generated_notes.replace("#","")
                generated_notes = generated_notes.replace("@","")
                generated_notes = generated_notes.replace("*","")
                generated_notes = generated_notes.replace("-","")
                generated_notes = generated_notes.replace("'","")
                generated_notes = generated_notes.replace('"','')
                generated_notes = generated_notes.replace("_","")
                
                audio_transcript = audio_transcription(generated_notes)
                st.audio(audio_transcript)
            
        #quiz
        with st.container(border=True):
            st.subheader(f"Quiz ({selected_option} level)")
            
            #the portion below will be replaced by API call
            with st.spinner("Generating Quiz"):
                quizzes = quiz_generator(pil_images, selected_option)
                st.markdown(quizzes)
        
