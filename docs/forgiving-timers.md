# Forgiving Timers for ADHD Minds

The standard Pomodoro timer is designed for neurotypical executive function. When the bell rings and you're in the middle of something meaningful, you're forced into an either/or: stop what you're doing (and feel interrupted) or ignore the timer (and feel guilty). Neither outcome builds trust in your productivity system.

## The Problem with Timer Shame

Every time a timer "fails" you, it's not actually the timer that fails — it's the assumption that a fixed-duration block is the One True Way to work. For ADHD brains, that assumption carries shame. The timer isn't neutral; it's a judge that marks you as "off-task" when the bell goes off.

## Energy-Aware Timer Design

What if a timer didn't judge? What if it simply tracked and invited — without penalty?

### Core Principles

1. **No failure semantics** — a timer going off mid-task isn't a "failure," it's a data point.
2. **Seamless pause/resume** — you can step away and return without the "timer expired" guilt loop.
3. **Energy awareness, not clock-watching** — the focus is on your energy level, not how much time has passed.
4. **Optional check-ins, not mandates** — the timer asks "how are you feeling?" but never shames you for continuing.

### How It Works in Practice

**Step 1**: Start the timer with a simple intent: "I'm going to work on this for a bit, and the timer will note where I am."

**Step 2**: When the timer chime sounds, you have three choices:
- Continue working — no penalty, no guilt. The timer was just noting time passed.
- Take a short break — the timer pauses your session, remembers your place.
- Switch tasks — the timer marks where you stopped, and you can resume later.

**Step 3**: After the session, optionally log your energy level: higher, lower, or same. That's the only "metric."

### Comparison: Standard vs. Forgiving

| Feature | Standard Pomodoro | Forgiving Timer |
|---|---|---|
| Fixed duration | 25 minutes | Flexible, user-defined |
| Mid-task bell | "You must stop" | "Just noting time passed" |
| Skipping break | Guilt-inducing | Fully optional |
| Energy tracking | None | Optional post-session check-in |
| Resuming after break | "Lost the session" | "Remembered your place" |

### Implementation: A Simple Script

If you want to try this without buying new software, here's a minimal bash script you can use:

```bash
#!/bin/bash
# forgiving-timer.sh
# Usage: ./forgiving-timer.sh 30
# This will chime after 30 minutes but not judge you.

SECONDS=$1
ELAPSED=0

echo "Timer started. Press Ctrl+C to stop early at any time."

while [ $ELAPSED -lt $SECONDS ]; do
  sleep 30
  ELAPSED=$((ELAPSED + 30))
  REMAINING=$((SECONDS - ELAPSED))
  if [ $REMAINING -le 0 ]; then
    echo "⏰ Time noted. You're free to continue, take a break, or switch tasks — no guilt."
    beep -f 440 -l 200
    break
  fi
  echo "⏱️  $REMAINING seconds remaining (optional: note your energy level)"
done
```

Make it executable: `chmod +x forgiving-timer.sh`

Run it: `./forgiving-timer.sh 30`

The script just notes when time passes. You do what you need to do. No shame pipeline.

### Why This Matters

When a timer doesn't carry the weight of "you're doing productivity wrong if the bell rings at the wrong time," your brain can actually listen to what the timer *is* saying: "Hey, some time has passed. Check in with yourself if you want to."

That check-in is the real productivity tool. Everything else is noise.

---

*Try this*: Set a forgiving timer for 20 minutes on a task you've been avoiding. When it chimes, before you do anything else, simply note your energy level: higher, lower, or same. That's the only "output." See what data emerges after a few days.