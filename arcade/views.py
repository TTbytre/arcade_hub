from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Min, Max
from django.shortcuts import redirect, render
from .models import GameScore


def register_view(request):
    if request.user.is_authenticated:
        return redirect('lobby')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('lobby')
    else:
        form = UserCreationForm()

    return render(request, 'arcade/register.html', {'form': form})


@login_required
def lobby_view(request):
    if request.method == 'POST':
        game = request.POST.get('game')
        raw_score = request.POST.get('score')
        if game in dict(GameScore.GAME_CHOICES) and raw_score is not None:
            try:
                score_val = int(raw_score)
                if score_val > 0:
                    GameScore.objects.create(
                        user=request.user,
                        game=game,
                        score=score_val,
                    )
            except ValueError:
                pass
        return redirect('lobby')

    my_scores = GameScore.objects.filter(user=request.user)
    best_reaction = my_scores.filter(game='reaction').aggregate(best=Min('score'))['best']
    best_math = my_scores.filter(game='math').aggregate(best=Max('score'))['best']
    recent_scores = my_scores[:10]

    return render(request, 'arcade/lobby.html', {
        'best_reaction': best_reaction,
        'best_math': best_math,
        'recent_scores': recent_scores,
    })