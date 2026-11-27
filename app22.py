import json
import os
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="AI Prompt Evaluation Studio Pro",
    page_icon="🎯",
    layout="wide",
)

st.title("🎯 AI-Powered Prompt Evaluation Studio")
st.caption("Evaluate • Compare Live Outputs • Iterate • Export")

api_key = os.environ.get("GROQ_API_KEY")

client = Groq(api_key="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")

SCENARIOS = {
    "Business": {
        "Beginner": "Create a professional email explaining a one-week project delay to a client.",
        "Intermediate": "Convert meeting notes into decisions, action items, owners, and deadlines.",
        "Advanced": "Analyze quarterly business performance and produce an executive report with risks and recommendations.",
    },
    "HR": {
        "Beginner": "Create a job description for a Python developer.",
        "Intermediate": "Generate structured interview questions for an AI/ML engineer.",
        "Advanced": "Evaluate candidate responses against competencies and provide structured feedback.",
    },
    "Marketing": {
        "Beginner": "Create a LinkedIn post announcing a new tech product.",
        "Intermediate": "Design a multi-channel marketing campaign for a new product.",
        "Advanced": "Create a complete go-to-market strategy for a target market.",
    },
    "Data Analytics": {
        "Beginner": "Summarize monthly sales performance.",
        "Intermediate": "Analyze sales data and identify trends, patterns, and anomalies.",
        "Advanced": "Analyze business metrics and produce actionable executive insights.",
    },
    "Software Development": {
        "Beginner": "Write a clean Python function to compute factorial with input validation.",
        "Intermediate": "Design a REST API using Python and FastAPI with error handling.",
        "Advanced": "Perform a code review covering security, performance, and maintainability.",
    },
}

CRITERIA = {
    "Role": "Does the prompt clearly define who the AI should act as?",
    "Goal": "Does the prompt clearly state what task needs to be accomplished?",
    "Context": "Does the prompt provide relevant background, audience, or domain details?",
    "Constraints": "Does the prompt set clear rules, limits, length, or edge-case boundaries?",
    "Format": "Does the prompt specify the expected output structure (table, JSON, list, sections)?",
    "Style": "Does the prompt specify tone, clarity, or communication style?",
}

if "history" not in st.session_state:
    st.session_state.history = []

with st.sidebar:
    st.header("⚙️ Studio Settings")
    model_name = st.text_input("Groq Model", value="openai/gpt-oss-20b")
    domain = st.selectbox("Domain", list(SCENARIOS.keys()) + ["Custom"])
    level = st.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])

    if domain == "Custom":
        challenge = st.text_area(
            "Custom Challenge Description",
            placeholder="Describe the task or problem your prompt should solve...",
            height=100,
        )
    else:
        challenge = SCENARIOS[domain][level]

    run_live_comparison = st.checkbox(
        "Run live Before vs. After test",
        value=True,
        help="Executes both your prompt and the AI-optimized prompt on the challenge.",
    )

st.subheader("1️⃣ Challenge & Prompt")
st.info(f"**Active Challenge ({domain} • {level}):** {challenge or 'Enter a custom challenge in the sidebar.'}")

default_prompt = (
    "Act as a senior data analyst. Analyze monthly product sales and highlight underperforming items "
    "with possible causes. Return a markdown table and three action items using a concise, objective tone."
)
user_prompt = st.text_area("Your Prompt", value=default_prompt, height=180)


def evaluate_prompt(prompt_text: str, challenge_text: str, difficulty_level: str, model: str) -> dict:
    criteria_block = "\n".join(f"- {k}: {v}" for k, v in CRITERIA.items())
    system_prompt = f"""You are an expert Prompt Engineering evaluator.
Evaluate the user's prompt against these six criteria:
{criteria_block}

Challenge: {challenge_text}
Difficulty: {difficulty_level}

Scoring guide:
0-2 = Missing | 3-4 = Weak | 5-6 = Basic | 7-8 = Good | 9 = Excellent | 10 = Outstanding

Be objective and constructive. Do NOT compute overall_score; return exact numeric scores (0-10) for each criterion."""

    schema = {
        "name": "prompt_evaluation_v2",
        "strict": True,
        "schema": {
            "type": "object",
            "properties": {
                "scores": {
                    "type": "object",
                    "properties": {
                        "Role": {"type": "number"},
                        "Goal": {"type": "number"},
                        "Context": {"type": "number"},
                        "Constraints": {"type": "number"},
                        "Format": {"type": "number"},
                        "Style": {"type": "number"},
                    },
                    "required": ["Role", "Goal", "Context", "Constraints", "Format", "Style"],
                    "additionalProperties": False,
                },
                "explanations": {
                    "type": "object",
                    "properties": {
                        "Role": {"type": "string"},
                        "Goal": {"type": "string"},
                        "Context": {"type": "string"},
                        "Constraints": {"type": "string"},
                        "Format": {"type": "string"},
                        "Style": {"type": "string"},
                    },
                    "required": ["Role", "Goal", "Context", "Constraints", "Format", "Style"],
                    "additionalProperties": False,
                },
                "strengths": {"type": "array", "items": {"type": "string"}},
                "weaknesses": {"type": "array", "items": {"type": "string"}},
                "missing_components": {"type": "array", "items": {"type": "string"}},
                "recommendations": {"type": "array", "items": {"type": "string"}},
                "optimized_prompt": {"type": "string"},
            },
            "required": [
                "scores",
                "explanations",
                "strengths",
                "weaknesses",
                "missing_components",
                "recommendations",
                "optimized_prompt",
            ],
            "additionalProperties": False,
        },
    }

    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Evaluate this prompt:\n\n{prompt_text}"},
        ],
        response_format={"type": "json_schema", "json_schema": schema},
        temperature=0.2,
    )
    data = json.loads(resp.choices[0].message.content)
    total = sum(data["scores"].values())
    data["overall_score"] = round((total / 60) * 100)
    return data


def run_prompt_on_challenge(prompt_to_run: str, challenge_text: str, model: str) -> str:
    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": prompt_to_run},
            {"role": "user", "content": challenge_text},
        ],
        temperature=0.4,
    )
    return resp.choices[0].message.content


if st.button("🚀 Evaluate Prompt", type="primary", use_container_width=True):
    if not user_prompt.strip():
        st.warning("Please enter a prompt before evaluating.")
    elif not challenge.strip():
        st.warning("Please provide a challenge description.")
    else:
        with st.spinner("Evaluating prompt and generating improvements..."):
            try:
                eval_result = evaluate_prompt(user_prompt, challenge, level, model_name)
                live_original, live_optimized = None, None
                if run_live_comparison:
                    live_original = run_prompt_on_challenge(user_prompt, challenge, model_name)
                    live_optimized = run_prompt_on_challenge(
                        eval_result["optimized_prompt"], challenge, model_name
                    )

                st.session_state.latest = {
                    "evaluation": eval_result,
                    "original_prompt": user_prompt,
                    "challenge": challenge,
                    "domain": domain,
                    "level": level,
                    "live_original": live_original,
                    "live_optimized": live_optimized,
                }
                st.session_state.history.append(
                    {
                        "Attempt": len(st.session_state.history) + 1,
                        "Score": eval_result["overall_score"],
                        "Domain": domain,
                        "Preview": user_prompt[:45].replace("\n", " "),
                    }
                )
            except Exception as exc:
                st.error(f"Evaluation failed: {exc}")

if "latest" in st.session_state:
    bundle = st.session_state.latest
    res = bundle["evaluation"]
    scores = res["scores"]
    overall = res["overall_score"]

    st.divider()
    st.subheader("2️⃣ Evaluation Dashboard")

    m1, m2, m3 = st.columns(3)
    m1.metric("Overall Score", f"{overall}/100")
    if overall >= 90:
        tier = "🏆 Excellent"
    elif overall >= 75:
        tier = "🌟 Strong"
    elif overall >= 60:
        tier = "👍 Good"
    elif overall >= 40:
        tier = "⚠️ Needs Work"
    else:
        tier = "🔴 Foundation"
    m2.metric("Quality Tier", tier)
    m3.metric("Evaluations Run", len(st.session_state.history))

    left, right = st.columns([1, 1.2])
    with left:
        for crit, val in scores.items():
            st.markdown(f"**{crit}:** {val}/10")
            st.progress(min(max(int(val * 10), 0), 100))

    with right:
        cats = list(scores.keys()) + [list(scores.keys())[0]]
        vals = list(scores.values()) + [list(scores.values())[0]]
        radar = go.Figure(
            data=[
                go.Scatterpolar(
                    r=vals,
                    theta=cats,
                    fill="toself",
                    name="Current Prompt",
                )
            ]
        )
        radar.update_layout(
            title="Criteria Radar Profile",
            polar=dict(radialaxis=dict(visible=True, range=[0, 10])),
            showlegend=False,
        )
        st.plotly_chart(radar, use_container_width=True)

    st.subheader("🔍 Criterion Breakdown")
    df_crit = pd.DataFrame(
        {
            "Criterion": list(scores.keys()),
            "Score": list(scores.values()),
            "Explanation": [res["explanations"][k] for k in scores.keys()],
        }
    )
    st.dataframe(df_crit, use_container_width=True, hide_index=True)

    c_str, c_weak = st.columns(2)
    with c_str:
        st.markdown("### 💪 Strengths")
        for s in res["strengths"]:
            st.success(s)
    with c_weak:
        st.markdown("### ⚠️ Weaknesses & Gaps")
        for w in res["weaknesses"]:
            st.warning(w)
        for m in res["missing_components"]:
            st.error(f"Missing: {m}")

    st.markdown("### 💡 Recommendations")
    for rec in res["recommendations"]:
        st.write(f"• {rec}")

    st.markdown("### ✨ Optimized Prompt")
    st.code(res["optimized_prompt"], language="text")

    if bundle["live_original"] is not None and bundle["live_optimized"] is not None:
        st.markdown("### ⚡ Live Before vs. After Execution")
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("**Your Prompt Output**")
            st.write(bundle["live_original"])
        with col_b:
            st.markdown("**Optimized Prompt Output**")
            st.write(bundle["live_optimized"])

    report_md = f"""# Prompt Evaluation Report
- **Domain / Level:** {bundle['domain']} ({bundle['level']})
- **Overall Score:** {overall}/100

## Original Prompt
{bundle['original_prompt']}

## Scores
""" + "\n".join(f"- **{k}:** {v}/10 — {res['explanations'][k]}" for k, v in scores.items()) + f"""

## Optimized Prompt
{res['optimized_prompt']}
"""
    st.download_button(
        label="⬇️ Download Markdown Report",
        data=report_md,
        file_name="prompt_evaluation_report.md",
        mime="text/markdown",
    )

    if len(st.session_state.history) > 1:
        st.divider()
        st.subheader("📈 Score History Across Attempts")
        hist_df = pd.DataFrame(st.session_state.history)
        line_fig = go.Figure(
            data=[
                go.Scatter(
                    x=hist_df["Attempt"],
                    y=hist_df["Score"],
                    mode="lines+markers",
                    text=hist_df["Preview"],
                )
            ]
        )
        line_fig.update_layout(
            xaxis_title="Attempt",
            yaxis_title="Overall Score (0-100)",
            yaxis=dict(range=[0, 100]),
        )
        st.plotly_chart(line_fig, use_container_width=True)
st.title("CREATED BY BNS..✌")