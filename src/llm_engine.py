import os
import json
import requests
import google.generativeai as genai
from typing import Optional, Dict, Any

class LLMEngine:
    def __init__(self):
        self.gemini_key = os.getenv("GEMINI_API_KEY")
        self.openrouter_key = os.getenv("OPENROUTER_API_KEY")
        
        if self.gemini_key:
            genai.configure(api_key=self.gemini_key)
            
    def process_command(self, user_command: str) -> Dict[str, Any]:
        """
        Interprets the user command and returns a structured intent.
        """
        system_prompt = """
        You are an intelligent OS assistant. 
        Your goal is to map user natural language commands to specific tool calls.
        
        Available Tools:
        1. find_files(extension: str, path: str) - Find files by extension (e.g., .pdf, .txt). Path should be absolute or relative (default to .).
        2. move_files(extension: str, source_path: str, destination_path: str) - Move files of a certain extension from source to destination.
        3. create_website(folder_path: str, topic: str) - Create a website scaffold for a topic.
        4. git_push(folder_path: str, repo_name: str) - Initialize and push to git.
        
        Return a JSON object with the following structure:
        {
            "tool": "tool_name",
            "arguments": {
                "arg_name": "value"
            },
            "confidence": 0.9,
            "message": "Brief explanation of what will be done."
        }
        
        If the intent is unclear or no tool matches, return:
        {
            "tool": "unknown",
            "message": "I am not sure what you want to do. I can find files, move files, create websites, or push to git."
        }
        
        User Command:
        """
        
        # Try OpenRouter first if key exists
        if self.openrouter_key:
            try:
                print("Using OpenRouter...")
                return self._call_openrouter(system_prompt, user_command)
            except Exception as e:
                print(f"OpenRouter failed: {e}. Trying Gemini...")
        
        if self.gemini_key:
            print("Using Gemini...")
            return self._call_gemini(system_prompt, user_command)
            
        raise Exception("No API keys found! Please set GEMINI_API_KEY or OPENROUTER_API_KEY in .env")

    def _call_openrouter(self, system_prompt, user_command):
        response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {self.openrouter_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": "google/gemini-2.0-flash-exp:free", # Free model
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_command}
                ],
                "response_format": {"type": "json_object"}
            }
        )
        if response.status_code != 200:
             # Try fallback model if this one fails or is rate limited?
             # For now just raise
             raise Exception(f"OpenRouter Error: {response.text}")
             
        content = response.json()['choices'][0]['message']['content']
        # Clean up code blocks if present
        if "```json" in content:
            content = content.replace("```json", "").replace("```", "")
        return json.loads(content)

    def _call_gemini(self, system_prompt, user_command):
        model = genai.GenerativeModel('gemini-1.5-flash', generation_config={"response_mime_type": "application/json"})
        response = model.generate_content(f"{system_prompt}\n{user_command}")
        return json.loads(response.text)
