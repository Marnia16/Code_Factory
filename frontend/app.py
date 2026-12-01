import sys
from pathlib import Path

# Add the project root to Python's import path.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
from pathlib import Path

from backend.orchestrator.workflow import run_workflow


st.set_page_config(
    page_title="Code Factory",
    page_icon="🏭",
    layout="wide"
)

st.title("🏭 Code Factory")
st.subheader("Agentic Software Development Platform")

st.write(
    "Transform your software idea into a generated project "
    "using collaborative AI agents."
)

st.divider()

project_idea = st.text_area(
    "Describe your project idea",
    placeholder=(
        "Example: Build a student management system "
        "with authentication, attendance and marks management..."
    ),
    height=200
)

if st.button("Generate Project", type="primary"):

    if not project_idea.strip():
        st.warning("Please enter a project idea.")

    else:
        try:
            with st.spinner(
                "Code Factory agents are working..."
            ):
                results = run_workflow(project_idea)

            st.success("Project generation completed!")

            st.subheader("Workflow Results")

            for stage, status in results.items():
                st.write(f"**{stage}:** {status if isinstance(status, str) else 'Completed'}")

            output_dir = Path(
                "projects/generated_project/output"
            )

            if output_dir.exists():
                st.subheader("Generated Files")

                for file_path in sorted(output_dir.rglob("*")):
                    if file_path.is_file():
                        st.write(
                            str(file_path.relative_to(output_dir))
                        )

                readme = output_dir / "README.md"

                if readme.exists():
                    with st.expander("View Generated README"):
                        st.markdown(
                            readme.read_text(encoding="utf-8")
                        )

        except Exception as error:
            st.error(f"Project generation failed: {error}")
