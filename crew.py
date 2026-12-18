from crewai import Crew, Task, Process
from agents import create_agents


def run_admission_system(llm, student, requirements):

    agent1, agent2 = create_agents(llm)

    # Task 1
    eligibility_task = Task(

        description=f"""
        Student information:
        {student}

        University admission requirements:
        {requirements}

        Evaluate the student's eligibility.

        Check:
        1. Academic qualification
        2. CGPA
        3. English language requirements
        4. Other admission conditions

        Give the result as:
        Eligible, Not Eligible, or Uncertain.

        Explain any missing requirements.
        Do not invent information.
        """,

        expected_output=(
            "Eligibility assessment with explanations."
        ),

        agent=agent1
    )

    # Task 2
    recommendation_task = Task(

        description="""
        Based on the student profile and the previous
        eligibility assessment:

        1. Recommend suitable academic programs.
        2. Explain why each program is suitable.
        3. Identify missing qualifications.
        4. Do not claim confirmed eligibility unless
           supported by the admission requirements.
        """,

        expected_output=(
            "Program recommendations with explanations."
        ),

        agent=agent2,

        context=[eligibility_task]
    )

    # Create crew
    crew = Crew(

        agents=[agent1, agent2],

        tasks=[
            eligibility_task,
            recommendation_task
        ],

        process=Process.sequential,

        verbose=True
    )

    return crew.kickoff()
