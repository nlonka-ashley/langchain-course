import os

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import AzureChatOpenAI, ChatOpenAI

load_dotenv()


def main():
    print("Hello from langchain-course!")
    print(os.getenv("OPENAI_API_KEY"))

    summary_template = """
    Given the following text, extract the following information:

    - The title of the text
    - The main points of the text

    The text: {text}
    """

    summary_prompt = PromptTemplate(
        template=summary_template, input_variables=["text"]
    )

    llm = AzureChatOpenAI(
        deployment_name="gpt-4o",  # Your Azure deployment name
        temperature=0,
        api_key=os.getenv("OPENAI_API_KEY"),
        azure_endpoint=os.getenv("OPENAI_API_URL"),
        api_version="2024-02-15-preview"
    )
    chain = summary_prompt | llm

   
    response = chain.invoke(input={"text": "Cat behavior is a complex mix of independent, solitary instincts and social needs, heavily influenced by their predatory and crepuscular nature. They communicate through vocalizations, body language (like tail and ear position), and actions such as rubbing and grooming. Key behaviors include being most active at dawn and dusk, a strong hunting drive, territorial marking, and fastidious grooming habits. "})
    print(response.content)


if __name__ == "__main__":
    main()

