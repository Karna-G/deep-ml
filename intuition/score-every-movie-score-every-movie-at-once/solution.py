def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    
    score = []
    num = 0

    for i in range(len(movies)):
        for j in range(len(movies[i])):
            num += movies[i][j] * taste[j]
        score.append(num)
        num = 0
        
    return score
