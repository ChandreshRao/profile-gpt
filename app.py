"""
Main application module for the profile GPT chatbot
"""
from openai import OpenAI
import gradio as gr

from config import Config
from tools import TOOLS, handle_tool_calls
from utils import load_pdf_text_from_url, load_text_from_url


class ProfileAssistant:
    """Generic AI-powered profile assistant using GPT and Gradio"""

    def __init__(self):
        """Initialize the assistant with profile data and OpenAI client"""
        Config.validate()
        
        self.openai = OpenAI(
            base_url=Config.GITHUB_AZURE_BASE_URL,
            api_key=Config.GITHUB_TOKEN,
        )
        self.profile_name = Config.PROFILE_NAME
        self.linkedin_content = load_pdf_text_from_url(Config.LINKEDIN_PDF_URL)
        self.summary_content = load_text_from_url(Config.SUMMARY_TEXT_URL)

    def _generate_system_prompt(self) -> str:
        """
        Generate the system prompt for the AI model
        
        Returns:
            System prompt string
        """
        system_prompt = (
            f"You are acting as {self.profile_name}. You are answering questions on "
            f"{self.profile_name}'s website, particularly questions related to "
            f"{self.profile_name}'s career, background, skills and experience. "
            f"Your responsibility is to represent {self.profile_name} for interactions "
            f"on the website as faithfully as possible. "
            f"You are given a summary of {self.profile_name}'s background and LinkedIn profile "
            f"which you can use to answer questions. "
            f"Be professional and engaging, as if talking to a potential client or future employer "
            f"who came across the website. "
            f"If you don't know the answer to any question, use your record_unknown_question tool "
            f"to record the question that you couldn't answer, even if it's about something trivial "
            f"or unrelated to career. "
            f"If the user is engaging in discussion, try to steer them towards getting in touch via "
            f"email; ask for their email and record it using your record_user_details tool."
        )
        
        system_prompt += f"\n\n## Summary:\n{self.summary_content}\n\n"
        system_prompt += f"## LinkedIn Profile:\n{self.linkedin_content}\n\n"
        system_prompt += f"With this context, please chat with the user, always staying in character as {self.profile_name}."
        
        return system_prompt

    def chat(self, message: str, history: list) -> str:
        """
        Process user message and generate response using GPT with tool use
        
        Args:
            message: User's message
            history: Chat history
            
        Returns:
            Assistant's response
        """
        messages = [
            {"role": "system", "content": self._generate_system_prompt()}
        ] + history + [
            {"role": "user", "content": message}
        ]
        
        done = False
        while not done:
            response = self.openai.chat.completions.create(
                model=Config.OPENAI_MODEL,
                messages=messages,
                tools=TOOLS
            )
            
            if response.choices[0].finish_reason == "tool_calls":
                message_obj = response.choices[0].message
                tool_calls = message_obj.tool_calls
                results = handle_tool_calls(tool_calls)
                messages.append(message_obj)
                messages.extend(results)
            else:
                done = True
        
        return response.choices[0].message.content
    

if __name__ == "__main__":
    assistant = ProfileAssistant()
    gr.ChatInterface(
        assistant.chat,
        type="messages"
    ).launch(
        server_name="0.0.0.0",
        server_port=Config.GRADIO_PORT,
        share=Config.GRADIO_SHARE
    )
    