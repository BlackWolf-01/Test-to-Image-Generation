from config import hf_api_key
from datetime import datetime
from huggingface_hub import InferenceClient
from PIL import Image
MODELS = ["ByteDance/SDXL-Lightning","stabilityai/stable-diffusion-xl-base-1.0", "stabilityai/sdxl-turbo", "runwayml/stable-diffusion-v1-5",]
client = InferenceClient(api_key= hf_api_key)
print(f'Primary Model{MODELS[0]}')
print('Type "quit" to exit')
while True:
    prompt = input('Enter an image description.').strip()
    if prompt.lower() == 'quit':
        break
    if not prompt:
        continue
    print('Generating...')
    image = None
    for model in MODELS:
        try:
            image = client.text_to_image(prompt, model = model)
            break
        except Exception:
            print('Executing next')
            continue
    if image :
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'Generated_{timestamp}.png'
        image.save(filename)
        print('Saved', filename)
        image.show()
        print()
    else:
        print('Error! All models failed, check your API key.')
    
print('Good-bye')