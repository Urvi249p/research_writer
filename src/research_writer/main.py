from research_writer.crew import ResearchWriterCrew


def run():
    topic = input("Enter topic: ")

    result = (
        ResearchWriterCrew()
        .crew()
        .kickoff(inputs={"topic": topic})
    )

    print("\n")
    print(result)


if __name__ == "__main__":
    run()