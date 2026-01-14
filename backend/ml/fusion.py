# Simple voting-based fusion for now
# Later we can replace this with weighted fusion or an ML classifier

def fuse_emotions(face, voice, text):
    votes = []

    for result in [face, voice, text]:
        if result is not None:
            votes.append(result["emotion"])

    if not votes:
        return "unknown"

    # return the emotion which appears most often
    return max(set(votes), key=votes.count)
