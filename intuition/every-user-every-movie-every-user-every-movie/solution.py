def all_scores(movies, tastes):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # tastes: everyone's tastes (a numpy array), one column per person: tastes[:, j] is how much person j likes each genre
    # return a table: one row per movie, one column per person, each cell how much that person will enjoy that movie
    
    scores = [[] for _ in range(len(movies))]
    num = 0

    for i in range(len(tastes[0])):
        for j in range(len(movies)):
            for k in range(len(tastes)):
                num += movies[j][k] * tastes[k][i]
            scores[j].append(num)
            num = 0
    return scores


