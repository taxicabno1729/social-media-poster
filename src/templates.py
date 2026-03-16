class Templates:
    @staticmethod
    def get_announcement_template(product_name: str, features: list) -> str:
        features_str = "\n".join([f"- {f}" for f in features])
        return f"Excited to announce {product_name}! 🚀\n\nKey features include:\n{features_str}\n\nCheck it out now!"

    @staticmethod
    def get_milestone_template(milestone: str) -> str:
        return f"We just hit a huge milestone: {milestone}! 🎉\n\nThank you to everyone who supported us along the way. Here's to many more!"

    @staticmethod
    def get_weekly_update_template(updates: list) -> str:
        updates_str = "\n".join([f"🔸 {u}" for u in updates])
        return f"Weekly Update 📅\n\nHere's what we've been up to this week:\n{updates_str}\n\nStay tuned for more updates next week!"
