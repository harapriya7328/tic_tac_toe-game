from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .minimax import best_move
import json


def index(request):
    return render(request, 'game/index.html')


@csrf_exempt
def ai_move(request):

    if request.method == "POST":

        data = json.loads(request.body)

        board = data['board']

        move = best_move(board)

        return JsonResponse({
            'move': move
        })

    return JsonResponse({
        'error': 'Only POST request allowed'
    })