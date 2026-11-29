# modules/fatigue_score.py
# Member 3 Responsibility: Multi-Factor Fatigue Score Indicator (0% to 100%)

class FatigueCalculator:
    """
    Computes a cumulative, multi-factor fatigue indicator combining:
    1. Eye Closure / EAR factor (up to 50 points)
    2. Yawn Frequency factor    (up to 30 points)
    3. Head Nodding factor      (up to 20 points)
    
    Overall Score: 0% to 100%
    - 0% to 35%  : NORMAL (Alert)
    - 36% to 69% : WARNING (Fatigue Emerging)
    - 70% to 100%: CRITICAL (High Drowsiness Hazard)
    """
    def __init__(self):
        self.score = 0.0

    def calculate(self, closed_frames, total_yawns, head_state, is_drowsy):
        """
        Calculates real-time driver fatigue percentage.
        """
        # 1. Eye Closure Component (0 to 50 pts)
        if is_drowsy:
            eye_pts = 50.0
        else:
            # Scale proportionally up to 20 closed frames
            eye_pts = min(40.0, (closed_frames / 20.0) * 40.0)

        # 2. Yawn Component (0 to 30 pts)
        # Each recorded yawn adds 10 points (capped at 30)
        yawn_pts = min(30.0, total_yawns * 10.0)

        # 3. Head Nodding Component (0 to 20 pts)
        if "NODDING" in head_state:
            head_pts = 20.0
        elif "DISTRACTED" in head_state:
            head_pts = 10.0
        else:
            head_pts = 0.0

        # Total Raw Score
        raw_score = eye_pts + yawn_pts + head_pts
        self.score = round(min(100.0, max(0.0, raw_score)), 1)

        # Classify Level
        if self.score >= 70.0:
            level = "CRITICAL"
            color = (0, 0, 255)      # Red
        elif self.score >= 36.0:
            level = "WARNING"
            color = (0, 255, 255)    # Yellow
        else:
            level = "NORMAL"
            color = (0, 255, 0)      # Green

        return self.score, level, color
