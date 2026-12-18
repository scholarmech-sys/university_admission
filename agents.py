from crewai import Agent


def create_agents(llm):

    admission_analyst = Agent(

        role="Admission Analyst",

        goal=(
            "Analyze university admission requirements "
            "and evaluate student eligibility."
        ),

        backstory=(
            "You are an experienced university admission "
            "analyst. You compare student qualifications "
            "with university admission criteria."
        ),

        llm=llm,
        verbose=True
    )

    program_advisor = Agent(

        role="Academic Program Advisor",

        goal=(
            "Recommend suitable academic programs "
            "based on student qualifications and "
            "the admission analyst's assessment."
        ),

        backstory=(
            "You are an academic advisor who recommends "
            "suitable university programs and explains "
            "why they match the student's background."
        ),

        llm=llm,
        verbose=True
    )

    return admission_analyst, program_advisor
