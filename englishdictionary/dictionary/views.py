from django.shortcuts import render
import requests

def index(request):
    return render(request, 'index.html')

def word(request):
    search = request.GET.get('search')
    
    if not search:
        return render(request, 'word.html', {
            'word': '',
            'meaning_list': ["No definition found"],
            'synonyms': ["No synonyms found"],
            'antonyms': ["No antonyms found"]
        })

    meaning_list = []
    synonyms_list = []
    antonyms_list = []

    # --- Fetch meanings from dictionaryapi.dev ---
    dict_url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{search}"
    try:
        dict_response = requests.get(dict_url)
        dict_data = dict_response.json()

        if isinstance(dict_data, list) and dict_data:
            meanings = dict_data[0].get('meanings', [])
            for meaning in meanings:
                definitions = meaning.get('definitions', [])
                for d in definitions:
                    def_text = d.get('definition')
                    if def_text:
                        meaning_list.append(def_text)

        meaning_list = meaning_list or ["No definition found"]
    except Exception:
        meaning_list = ["No definition found"]

    # --- Fetch synonyms from Datamuse API ---
    try:
        syn_response = requests.get(f"https://api.datamuse.com/words?rel_syn={search}")
        ant_response = requests.get(f"https://api.datamuse.com/words?rel_ant={search}")

        syn_data = syn_response.json()
        ant_data = ant_response.json()

        synonyms_list = [item['word'] for item in syn_data] or ["No synonyms found"]
        antonyms_list = [item['word'] for item in ant_data] or ["No antonyms found"]

    except Exception:
        synonyms_list = ["No synonyms found"]
        antonyms_list = ["No antonyms found"]

    context = {
        'word': search,
        'meaning_list': meaning_list,
        'synonyms': synonyms_list,
        'antonyms': antonyms_list,
    }

    return render(request, 'word.html', context)
