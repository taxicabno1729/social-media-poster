import sys
import os
from concurrent.futures import ThreadPoolExecutor

# Add current dir to python path to avoid module issues
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.platforms import TwitterPlatform, LinkedInPlatform, SubstackPlatform, FarcasterPlatform
from src.scheduler import Scheduler
from src.ai_support import AIAssistant
from src.templates import Templates

def main():
    print("Starting Social Media Poster...", flush=True)

    # Initialize AI Assistant
    ai = AIAssistant()

    # Initialize Platforms
    platforms = [
        TwitterPlatform(),
        LinkedInPlatform(),
        SubstackPlatform(),
        FarcasterPlatform()
    ]

    # Initialize Scheduler
    scheduler = Scheduler()

    # Define tasks
    def daily_announcement():
        print("\n--- Running Daily Announcement Task ---", flush=True)
        features = ["Platform Support", "Automated Scheduling", "AI Content Generation"]
        base_content = Templates.get_announcement_template("Social Media Poster v1.0", features)

        def post_to_platform(platform):
            # Optimize the template content for each platform
            optimized_content = ai.optimize_text(base_content, platform.name)
            platform.post(optimized_content)

        with ThreadPoolExecutor() as executor:
            executor.map(post_to_platform, platforms)

    def weekly_update():
        print("\n--- Running Weekly Update Task ---", flush=True)
        updates = ["Added Substack support", "Added Farcaster support", "Improved AI prompts"]
        base_content = Templates.get_weekly_update_template(updates)

        def post_to_platform(platform):
             optimized_content = ai.optimize_text(base_content, platform.name)
             platform.post(optimized_content)

        with ThreadPoolExecutor() as executor:
            executor.map(post_to_platform, platforms)

    def ai_generated_post(topic):
        print(f"\n--- Generating AI Post on '{topic}' ---", flush=True)

        def post_to_platform(platform):
            content = ai.generate_post(topic, platform.name)
            platform.post(content)

        with ThreadPoolExecutor() as executor:
            executor.map(post_to_platform, platforms)

    # Schedule tasks
    scheduler.schedule_daily("10:00", daily_announcement)
    scheduler.schedule_interval(5, ai_generated_post, "The Future of AI in Social Media")

    # Run once immediately for demonstration
    print("\n[Demo] Running immediate tasks:", flush=True)
    daily_announcement()
    weekly_update()
    ai_generated_post("Why Open Source is important")

    # Start the scheduler (blocking)
    print("\n[Scheduler] Starting background scheduler loop. Press Ctrl+C to stop.", flush=True)
    try:
        scheduler.start()
    except KeyboardInterrupt:
        print("Stopping scheduler...", flush=True)

if __name__ == "__main__":
    main()
