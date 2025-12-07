from transformers import VitsModel, AutoTokenizer
import torch
import sounddevice as sd
import soundfile as sf

# Load pre-trained model and tokenizer
model = VitsModel.from_pretrained("facebook/mms-tts-vie")
tokenizer = AutoTokenizer.from_pretrained("facebook/mms-tts-vie")

# Input text in Vietnamese
text = "Việt Nam là một đất nước có thiên nhiên phong phú và đa dạng. Từ vùng núi cao phía Bắc với những thung lũng xanh tươi, đến những bãi biển tuyệt đẹp miền Trung, và vùng đồng bằng sông Cửu Long màu mỡ phía Nam. Thiên nhiên Việt Nam còn nổi tiếng với vịnh Hạ Long hùng vĩ, rừng nguyên sinh Tây Nguyên, và hệ sinh thái đa dạng với nhiều loài động thực vật quý hiếm."

# Tokenize input text and generate speech waveform with PyTorch `pt` format
inputs = tokenizer(text, return_tensors="pt")

# Generate speech
with torch.no_grad():
    output = model(**inputs).waveform

# Play audio immediately
waveform = output.squeeze().cpu().numpy()
sample_rate = model.config.sampling_rate
sd.play(waveform, samplerate=sample_rate)
sd.wait()  # Wait for playback to finish

# Save audio to a file
output_file = "vietnamese_speech.wav"
sf.write(output_file, waveform, sample_rate)
print(f"Audio saved to {output_file}")
