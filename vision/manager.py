from memory import load_all_embeddings, save_embedding
from matcher import rank_locations
from confidence import assess_confidence


def process_observation(embedding, trusted_only=False):

    memories = load_all_embeddings(
        trusted_only=trusted_only
    )

    rankings = rank_locations(embedding, memories)

    return assess_confidence(rankings)


def retain_observation(embedding, tracker, working_memory):

    name, score, margin, status = process_observation(
        embedding
    )

    confirmed = tracker.update(name, status)

    if status == "duplicate":
        print("Redundant observation. Skipping save.")

    else:
        working_memory.add(
            embedding, name, score, status
        )

        if status == "unknown":
            print("Unknown location.")

        elif status == "ambiguous":
            print("Ambiguous recognition.")

        elif not confirmed:
            print("Waiting for consistent recognition.")

        else:
            trusted_name, _, _, trusted_status = (
                process_observation(
                    embedding, trusted_only=True
                )
            )

            if (
                trusted_name == name
                and trusted_status in ("recognized", "duplicate")
            ):
                save_embedding(
                    name, embedding, trusted=False
                )

                print("Provisional representation saved:", name)

            else:
                print("Insufficient trusted evidence.")

    return name, score, margin, status, confirmed