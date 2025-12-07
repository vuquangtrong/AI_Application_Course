# Patient chatbot with LangChain and LangGraph

Run:

``` bash
python3 chatbot_patient.py
```

Result:

```txt
Checking Pinecone index...
Index 'ai-ready-course' contains 20 vectors
Index already has data. Skipping data push.
----- New Query -----
User: I have a high fever and body aches
Chatbot: Having a high fever with body aches suggests you may have an infection. Here are some general recommendations:
- Drink plenty of water to stay hydrated.
- Take over-the-counter fever reducers such as acetaminophen or ibuprofen.
- Get plenty of rest.

However, if your fever persists beyond 3 days or if it exceeds 103°F (39.4°C), it is important to seek medical attention immediately. If you experience additional symptoms like severe headache, confusion, or other concerning signs, seek emergency care.

If you have any other symptoms or concerns, please let me know.


----- New Query -----
User: I'm experiencing chest pain and shortness of breath
Chatbot: Chest pain and shortness of breath can be serious symptoms. If you are also experiencing sweating, these could be potential signs of a heart attack, and you should call emergency services (911) immediately. Do not drive yourself; wait for emergency personnel. If you have aspirin and are not allergic, chewing it while waiting for help may be advised.

If your symptoms are related to a persistent cough, it could indicate a respiratory infection or pneumonia, in which case you should get evaluated by a doctor promptly.

If you think anxiety or panic attacks might be contributing, practicing deep breathing exercises and avoiding caffeine could help, but frequent or severe attacks require professional evaluation.

Given the seriousness of chest pain and shortness of breath, I strongly recommend seeking immediate medical attention to ensure your safety. If you have any other symptoms or details to share, please let me know.


----- New Query -----
User: I have a persistent cough and sore throat
Chatbot: Your symptoms of a persistent cough and sore throat could be due to a few different causes. If you also have difficulty swallowing, it might be pharyngitis or strep throat. In that case, you can try gargling with warm salt water several times daily, taking throat lozenges, and drinking warm fluids like tea with honey. If symptoms persist beyond 3 days or if you develop a high fever, it's important to see a doctor for further evaluation.

If you experience additional symptoms like chest pain or shortness of breath along with the cough, it could suggest a respiratory infection or pneumonia, and prompt medical evaluation is necessary.

For milder symptoms like a mild cough with runny nose and sneezing, it may be a common cold, which usually resolves in 7-10 days with rest and hydration.

If your cough and sore throat are concerning or worsening, I recommend seeing a healthcare professional for a thorough assessment. Would you like advice on any other symptoms or how to manage these symptoms at home?
```
