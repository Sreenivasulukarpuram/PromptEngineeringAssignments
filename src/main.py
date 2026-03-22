from prompts.zero_shot import zero_shot_prompt
from prompts.one_shot import one_shot_prompt
from prompts.few_shot import few_shot_prompt
from prompts.multi_shot import multi_shot_prompt
from prompts.chain_of_thought import chain_of_thought_prompt
from prompts.zero_shot_cot import zero_shot_cot_prompt


def main():

    print("\n---Zero Shot---")
    print("-" * 80)
    zero_shot_prompt()

    print("\n---One Shot---")
    print("-" * 80)
    one_shot_prompt()

    print("\n---Few Shot---")
    print("-" * 80)
    few_shot_prompt()

    print("\n---Multi Shot---")
    print("-" * 80)
    multi_shot_prompt()

    print("\n---Chain of Thought Shot---")
    print("-" * 80)
    chain_of_thought_prompt()

    print("\n---Zero Shot COT---")
    print("-" * 80)
    zero_shot_cot_prompt()


if __name__ == "__main__":
    main()    
