def honest_score(predictions, answers, trained_on):
    # predictions: what the model guessed for each of this month's customers, 1 = comes back, 0 = doesn't (a numpy array)
    # answers: what each customer really did, 1 = came back, 0 = didn't (a numpy array)
    # trained_on: 1 where the model was trained on that customer (it saw the answer), else 0 (a numpy array)
    # return the model's score: higher is better

    print("--------------")

    print(predictions)
    print(answers)

    predictions_ok = [1 if x == y else 0 for x, y in zip(predictions, answers)]

    print(predictions_ok)
   
    not_train_predictions_ok = [1 if y == 0 and x == 1 else 0 for x, y in zip(predictions_ok, trained_on)]
   
    print(trained_on)
    print(not_train_predictions_ok)

    n_element = len(list(filter(lambda x: x == 0, trained_on)))
    n_good_answer = len(list(filter(lambda x: x == 1, not_train_predictions_ok)))

   
    print(n_element)
    print(n_good_answer)
    
    return n_good_answer/n_element