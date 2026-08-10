import time

class SocialMediaUser:
    def __init__(self, username):
        self.username = username
        self.posts = []
        self.is_shadow_banned = False
        self.bad_content_score = 0 # Higher score means more likely to be banned
        self.clean_post_count = 0 # Counter for recovery actions
        self.recent_visibility_issues = 0 # How many recent posts had issues

    def _evaluate_post_content(self, content):
        """Simulates platform algorithm detecting 'bad' content."""
        bad_keywords = ["spam", "followback", "buy now", "click here", "scam", "free likes", "promo"]
        for keyword in bad_keywords:
            if keyword in content.lower():
                return True
        return False

    def post_content(self, content):
        is_bad = self._evaluate_post_content(content)
        if is_bad:
            self.bad_content_score += 2
            print(f"[{self.username}] Posted potentially problematic content: '{content[:30]}...' (Bad content score: {self.bad_content_score})")
        else:
            self.bad_content_score = max(0, self.bad_content_score - 1) # Reduce score for good content
            self.clean_post_count += 1
            print(f"[{self.username}] Posted clean content: '{content[:30]}...' (Bad content score: {self.bad_content_score})")

        # Simulate shadow ban trigger based on bad_content_score
        if self.bad_content_score >= 5 and not self.is_shadow_banned:
            self.is_shadow_banned = True
            print(f"--- ALERT: {self.username} has been shadow banned! ---")
            # This is where the shadow ban is triggered based on content analysis
        elif self.bad_content_score < 3 and self.is_shadow_banned and self.clean_post_count >= 3:
            # Simulate recovery: if score is low enough and enough clean posts
            self.is_shadow_banned = False
            self.clean_post_count = 0 # Reset for next recovery cycle
            print(f"--- CONGRATS: {self.username} shadow ban has been lifted! ---")
            # This is where the shadow ban is lifted after recovery actions

        visibility = "HIGH"
        if self.is_shadow_banned:
            visibility = "LOW (Shadow Banned)"
            self.recent_visibility_issues += 1
        else:
            self.recent_visibility_issues = max(0, self.recent_visibility_issues - 1)

        post_id = len(self.posts) + 1
        self.posts.append({"id": post_id, "content": content, "visibility": visibility, "timestamp": time.time()})
        print(f"  -> Post {post_id} visibility: {visibility}\n")
        return visibility

    def check_visibility_status(self):
        """
        Simulates a user checking their visibility, a key step in detecting shadow bans.
        This function directly relates to the article's 'detection' aspect.
        """
        print(f"\n--- Checking visibility status for {self.username} ---")
        if self.is_shadow_banned:
            print(f"  STATUS: {self.username} is currently shadow banned. Recent posts have LOW visibility.")
            print("  ACTION: Focus on posting high-quality, non-spammy content.")
            print("  TIP: Avoid using controversial hashtags or repetitive phrases.")
        elif self.recent_visibility_issues > 0:
            print(f"  STATUS: {self.username} might be at risk. Some recent posts had visibility issues.")
            print("  ACTION: Continue posting clean content and monitor engagement closely.")
        else:
            print(f"  STATUS: {self.username} appears to have normal visibility.")
            print("  ACTION: Keep up the good work!")
        print("--------------------------------------------------")
        return self.is_shadow_banned

    def attempt_recovery_actions(self):
        """
        Simulates taking actions to recover from a shadow ban.
        This function directly relates to the article's 'recovery' aspect.
        """
        if self.is_shadow_banned:
            print(f"\n--- {self.username} attempting recovery actions ---")
            print("  1. Posting more original, high-quality content.")
            self.post_content("Sharing a beautiful photo of nature. #photography #art")
            self.post_content("A thoughtful article on productivity tips. #worklife #motivation")
            print("  2. Taking a short break from aggressive posting.")
            time.sleep(1) # Simulate a short break
            print("  3. Reviewing past content for potential violations.")
            print("--------------------------------------------------")
        else:
            print(f"\n{self.username} is not shadow banned. No recovery actions needed at this time.")


# --- Main Simulation ---
if __name__ == "__main__":
    user = SocialMediaUser("TechBlogger")

    print("--- Initial State: User is active and posting ---")
    user.post_content("My first post! Hello world! #tech #programming")
    user.post_content("Check out my new blog post on Python tips! #python #coding")
    user.check_visibility_status()

    print("\n--- User starts posting problematic content, triggering a shadow ban ---")
    user.post_content("GET 1000 FOLLOWERS NOW! CLICK HERE! #followback #spam") # Bad content
    user.post_content("BUY MY NEW COURSE! LIMITED TIME OFFER! #scam #makemoney") # Bad content
    user.post_content("Free likes and shares! DM me for details! #spam #engagement") # Bad content
    user.post_content("Don't miss out on this amazing deal! #buy #promo") # Bad content
    user.post_content("Spammy content again to ensure ban trigger. #spam #bad") # Bad content

    user.check_visibility_status() # User detects the ban

    print("\n--- User attempts to recover from the shadow ban ---")
    user.attempt_recovery_actions()
    user.check_visibility_status() # Check again after initial recovery actions

    user.post_content("A genuine review of the latest gadget. #gadget #review") # Clean content
    user.post_content("Exploring the benefits of open-source software. #opensource #software") # Clean content
    user.check_visibility_status() # Check again

    user.post_content("My thoughts on the future of AI. #AI #futuretech") # Clean content
    user.check_visibility_status() # Ban should be lifted here after enough clean posts

    print("\n--- Final status ---")
    user.check_visibility_status()
    print("\nSimulation complete.")