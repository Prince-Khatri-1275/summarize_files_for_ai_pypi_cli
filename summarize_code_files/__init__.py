from .utils import summarize

if __name__ == "__main__":
    response = summarize(__file__, n_levels=2)

    print(response)