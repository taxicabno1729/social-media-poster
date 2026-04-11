import openai
import os

class AIAssistant:
    def __init__(self, api_key: str = None):
        """Initializes the AI Assistant with an OpenAI API key."""
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY")
        if self.api_key:
            openai.api_key = self.api_key
        else:
            print("Warning: OPENAI_API_KEY not set. AI features will be disabled or mocked.")

    def generate_post(self, topic: str, platform_name: str) -> str:
        """Generates a social media post using AI based on a topic and target platform."""
        if not self.api_key:
            return f"Mock AI generated post about '{topic}' for {platform_name}."

        prompt = f"Write a professional and engaging social media post about '{topic}' tailored for {platform_name}. Keep it under 280 characters if for Twitter."

        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a professional social media manager."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=150,
                temperature=0.7
            )
            return response.choices[0].message['content'].strip()
        except Exception as e:
            print(f"Error generating content with AI: {e}")
            return f"Error: Could not generate content for '{topic}'"

    def optimize_text(self, text: str, platform_name: str) -> str:
        """Optimizes existing text for a specific platform."""
        if not self.api_key:
             return f"[Optimized for {platform_name}]: {text}"

        prompt = f"Optimize the following text for a {platform_name} post. Make it engaging and professional.\n\nText: {text}"

        try:
             response = openai.ChatCompletion.create(
                 model="gpt-3.5-turbo",
                 messages=[
                     {"role": "system", "content": "You are a professional social media manager."},
                     {"role": "user", "content": prompt}
                 ],
                 max_tokens=200,
                 temperature=0.7
             )
             return response.choices[0].message['content'].strip()
        except Exception as e:
             print(f"Error optimizing content with AI: {e}")
             return text
