import google.generativeai as genai

genai.configure(api_key="AIzaSyBQrV7ifU1x4DAs_geBORH4mHEnotywVkA")
 
for m in genai.list_models():
    print(m.name)