from llama_cpp import Llama


try:
    LLM = Llama(
        model_path="Llama-3.2-3B-Instruct-UD-Q4_K_XL.gguf",
        n_ctx=16*1024
    )
except Exception as e:
    print(f"Error loading model: {e}")
    exit(1)


PROFILES = [
    """A software engineer, Henry, with 5 years of experience in full-stack development, proficient in Python, JavaScript, and cloud technologies.""",
    """Maria is a data scientist with expertise in machine learning, statistical analysis, and data visualization. She has worked on various projects involving big data and AI.""",
    """A project manager with a strong background in agile methodologies, team leadership, and stakeholder communication. He has successfully led multiple projects in the IT sector.""",
]


def get_name(llm, profile):
    """Use LLM to extract candidate name from profile."""

    system_prompt = "Extract the candidate's full name from the profile. Just return the name. If the name is not found, return 'Unknown'."

    user_prompt = f"Profile: {profile}"

    response = llm.create_chat_completion(
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0,
        max_tokens=50
    )
    return response['choices'][0]['message']['content']


def generate_resume(llm, profile):
    """Use LLM to generate a resume based on the candidate profile."""

    system_prompt = """You are an expert resume writer. Create a professional resume based on the provided candidate profile.
    Generate a detailed resume including sections such as Summary, Skills, Experience, and Education.
    Resume is written in markdown format. Do not add any comments or explanations or instructions, just provide the resume content."""

    user_prompt = f"Candidate Profile:\n{profile}"

    response = llm.create_chat_completion(
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.7,
        max_tokens=2000
    )
    return response['choices'][0]['message']['content']


def main():
    for profile in PROFILES:
        name = get_name(LLM, profile)
        resume = generate_resume(LLM, profile)

        filename = f"{name.replace(' ', '_')}_Resume.md"
        with open(filename, "w") as file:
            file.write(resume)
        print(f"Generated resume for {name}: {filename}")


if __name__ == "__main__":
    main()
