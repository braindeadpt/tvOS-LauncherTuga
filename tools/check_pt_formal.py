#!/usr/bin/env python3
"""CI check: res/values-pt must address the user as "você" (formal), never "tu".

Two rule classes:

1. ALWAYS INFORMAL — unambiguous second-person "tu" forms. Zero exceptions:
   possessives (teu/tua/…), object pronouns (te, contigo), present-tense
   tu-conjugations (queres, podes, tens, …) and tu infinitivo flexionado
   (quiseres, desativares, …).

2. IMPERATIVE-TU CANDIDATES — verb forms that are informal imperatives when
   used as commands ("Escolhe", "Carrega", "Permite") but are also legitimate
   3rd-person present indicative ("a app procura"), nouns ("marca") or
   adjectives ("ativa"). These fail the build UNLESS the (string key, form)
   pair is listed in EXCEPTIONS below with a documented justification.

Exit code 1 with a report when anything fails; 0 when clean.
"""

import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
PT_STRINGS = ROOT / "res" / "values-pt" / "strings.xml"

ALWAYS_INFORMAL = [
    # possessives / pronouns
    "teu", "tua", "teus", "tuas", "contigo", "tu", "te", "ti",
    # present tense, 2nd person singular (tu)
    "queres", "podes", "tens", "estás", "fazes", "consegues", "sabes",
    "dizes", "pões", "vais", "vês", "andas", "ouves", "sais", "vens", "dás", "lês",
    # infinitivo flexionado / futuro do subjuntivo forms of "tu"
    "quiseres", "usares", "desativares", "ativares", "terminares", "vires",
    "fizeres", "puderes", "tiveres", "estiveres", "disseres", "conseguires",
    "abrires", "fechares", "escolheres", "carregares", "permitires", "leres",
    "seguires", "removeres", "mudares", "entrares", "passares", "continuares",
    "veres", "deres", "saíres", "instalares", "atualizares", "clicares",
]

# Imperative-tu candidates: informal as commands, but legitimate in other uses.
IMPERATIVE_CANDIDATES = [
    "escolhe", "carrega", "toca", "prime", "abre", "liga", "desliga", "confirma",
    "introduz", "seleciona", "ativa", "desativa", "arrasta", "usa", "clica",
    "mantém", "adiciona", "verifica", "garante", "evita", "fecha", "instala",
    "atualiza", "experimenta", "volta", "continua", "insere", "escreve", "marca",
    "move", "copia", "apaga", "elimina", "guarda", "procura", "espera", "tenta",
    "começa", "inicia", "reinicia", "desliza", "larga", "pressiona", "segura",
    "navega", "personaliza", "configura", "ajusta", "aumenta", "diminui",
    "restaura", "repõe", "limpa", "esvazia", "completa", "finaliza", "termina",
    "aceita", "rejeita", "ignora", "permite", "bloqueia", "desbloqueia",
    "oculta", "mostra", "esconde", "cria", "acede", "muda", "remove", "define",
    "sai", "lê", "segue", "faz", "vai", "avança", "transfere", "emparelha",
]

# Documented exceptions (string key -> allowed forms). Justifications:
# "3rd person" = present indicative describing what a feature or the app does,
# not a command to the user; "noun" = the word is a noun in context;
# "adjective" = participle/adjective agreeing with a noun.
EXCEPTIONS = {
    # --- 3rd-person present indicative (feature descriptions) ---
    "power_service_desc": {"permite"},                        # "Permite que a TV Bela remapeie…" — describes the service
    "text_adds_a_presentation_card_to_home": {"adiciona"},    # "Adds a card" — feature description
    "text_automatically_follows_your_weather_locat": {"segue"},  # 3.ª pessoa do presente (descreve a função): «Segue automaticamente a sua localiz»
    "text_caffeine_enabled_tv_will_stay_awake_and": {"bloqueia"},  # 3.ª pessoa do presente (descreve a função): «tivada — a TV fica acordada e bloqueia o modo ambiente automático»
    "text_checks_github_releases_techgenius1_tvos": {"procura", "instala"},  # 3.ª pessoa do presente (descreve a função): «Procura novas versões nos GitHub Rele»
    "text_each_person_keeps_their_own_keep_watchin": {"mantém"},  # 3.ª pessoa do presente (descreve a função): «Cada pessoa mantém a sua própria linha de contin»
    "text_each_tv_brand_uses_different_package_and": {"usa", "marca"},  # 3.ª pessoa do presente (descreve a função): «Cada marca de TV usa nomes de pacote e atividade d»
    "text_grants_write_secure_settings_closes_port": {"fecha"},  # 3.ª pessoa do presente (descreve a função): «Concede as permissões e fecha a porta de depuração no fim»
    "text_grants_write_secure_settings_once_to_sel": {"fecha"},  # "[a app] fecha a ligação" — 3rd person present
    "setup_adb_close_steps": {"fecha"},                          # "a porta de depuração fecha automaticamente" — 3rd person present
    "text_home_button_fix_enabled_pressing_home_wi": {"abre"},  # 3.ª pessoa do presente (descreve a função): «Home ativada — ao premir Home abre o TV Bela.»
    "text_on_pressing_home_launches_tvos_launcher": {"abre"},  # 3.ª pessoa do presente (descreve a função): «Ativo — Ao premir Home abre o TV Bela»
    "text_the_home_button_opens_tvos_launcher": {"abre"},  # 3.ª pessoa do presente (descreve a função): «O botão Home abre o TV Bela»
    "text_keeps_network_adb_enabled_for_cleanyourt": {"mantém"},  # 3.ª pessoa do presente (descreve a função): «Mantém ADB de rede ativo para a limp»
    "text_uses_local_adb_to_grant_permissions_and": {"usa", "mantém"},  # 3.ª pessoa do presente (descreve a função): «Usa ADB local para conceder permi»
    "text_your_name_and_an_avatar_each_profile_kee": {"mantém"},  # 3.ª pessoa do presente (descreve a função): «nome e um avatar. Cada perfil mantém as suas apps e fundo»
    "text_wallpaper_quality_hint": {"mantém", "completa"},  # completa = adjective (resolução nativa completa)
    "text_long_press_volume_fix_enabled_for_tvs_wh": {"repete"},  # 3.ª pessoa do presente (descreve a função): «TVs onde segurar o volume não repete)»
    "text_this_resets_look_scenes_clock_and_langua": {"repõe"},  # 3.ª pessoa do presente (descreve a função): «Isto repõe a aparência, cenas, relógio e»
    "text_adb_is_active_selecting_install_will_dow": {"vai"},  # 3.ª pessoa do presente (descreve a função): «ADB ativo — escolher Instalar vai transferir e instalar»
    "text_adb_is_turned_off_secure_mode_selecting": {"vai"},  # 3.ª pessoa do presente (descreve a função): «o seguro) — escolher Instalar vai transferir»
    "text_please_download_cleanyourtv_first_it_wil": {"vai"},  # 3.ª pessoa do presente (descreve a função): «sfira primeiro o CleanYourTV. Vai transferir a versão mais rece»
    "text_secure_mode_selected_adb_will_grant_writ": {"vai"},  # 3.ª pessoa do presente (descreve a função): «Modo seguro selecionado — ADB vai conceder WRITE_SECURE_SETTING»
    "text_this_will_disable_keep_alive_and_remove": {"vai"},  # 3.ª pessoa do presente (descreve a função): «Isto vai desativar o manter ativo e re»
    "text_play_as_soon_as_the_tv_turns_on_signage": {"liga"},   # "assim que a TV liga" — the TV turns on
    "message_sleep_off_in_minutes": {"desliga"},                # the TV turns off in X min
    "presentation_web_the_page_opens_full_screen_on_the_tv_and_scro_cd0e902c": {"abre"},  # 3.ª pessoa do presente (descreve a função): «A página abre em ecrã inteiro na TV e deslo»
    "adb_wifi_instructions": {"abre", "lê", "emparelha"},       # "the overlay opens…", "TV Bela reads…"
    "adb_wifi_banner_handsfree_ready": {"lê"},  # 3.ª pessoa do presente (descreve a função): «relhamento automático pronto (lê automaticamente a porta e o c»
    "adb_wifi_banner_overlay_ready": {"mostra"},  # 3.ª pessoa do presente (descreve a função): «ível pronta (deteta a porta + mostra teclado numérico no ecrã)»
    "adb_wifi_overlay_perm_msg": {"fecha", "sai", "lê", "mostra"},  # 3.ª pessoa do presente (descreve a função): «Como o Android TV fecha o código de emparelhamento da»
    "message_security_warning_keep_alive_monitors_and_restore": {"restaura"},  # Keep Alive restores — 3rd person
    # --- nouns ---
    "cyt_brand_oem": {"marca"},                                 # brand/OEM label
    "text_quick_brand_filters": {"marca"},  # nome: «FILTROS RÁPIDOS DE MARCA»
    "text_search_filter_by_brand_or_model": {"marca"},  # nome: «🔍 Pesquisar / filtrar por marca ou modelo…»
    "text_search_tv_model_or_brand": {"marca"},  # nome: «Pesquisar modelo ou marca de TV»
    "text_pull_full_app_list_from_adb_and_match_mo_795599": {"completa", "marca"},  # nome: «Obter lista completa de apps do ADB e comparar mod»
    "text_waiting_for_approval": {"espera"},                    # "à espera de" — noun
    "presentation_invalid_wait": {"espera"},                    # "tempo de espera" — noun
    # --- adjectives / participles ---
    "text_enabled": {"ativa"},  # adjetivo/particípio: «[Ativa]»
    "text_one_scene_has_to_stay_on": {"ativa"},  # adjetivo/particípio: «enos uma cena deve permanecer ativa.»
    "adb_status_wifi_paired_on": {"ativa"},  # adjetivo/particípio: «arelhado · Depuração sem fios ativa»
    "adb_wifi_connect_port_found": {"ativa"},  # adjetivo/particípio: «✓ Depuração sem fios ATIVA (Porta de ligação: %1$d) — ab»
    "adb_wifi_toast_paired_keep_on": {"ativa"},  # adjetivo/particípio: «Mantenha a Depuração sem fios ATIVA e introduza a Porta de ligaçã»
    "text_mode_secure_auto_setup_close_adb_recomme": {"segura"},  # "configuração segura"
    "text_secure_setup_adb": {"segura"},  # adjetivo/particípio: «Configuração segura (ADB)»
    "text_switch_between_secure_auto_setup_persist": {"segura"},  # adjetivo/particípio: «Alternar entre configuração segura automática, ADB persistente o»
    "text_no_hidden_apps_hold_ok_on_any_app_on_the": {"oculta"},  # adjetivo/particípio: «Nenhuma aplicação oculta. Mantenha OK premido numa app»
    "settings_notif_hidden_apps_count": {"oculta"},  # adjetivo/particípio: «%s oculta(s)»
    "settings_notif_status_hidden": {"oculta"},  # adjetivo/particípio: «Oculta»
    "text_pull_full_app_list_from_adb_and_match_mo_17de20": {"completa"},  # adjetivo/particípio: «Obter lista completa de apps do ADB e comparar mod»
    "text_pulling_full_package_list_from_adb_and_c": {"completa"},  # adjetivo/particípio: «A obter lista completa de pacotes do ADB e a compara»
    "text_view_or_filter_the_complete_list_of_supp": {"completa"},  # adjetivo/particípio: «Ver ou filtrar a lista completa de modelos de TV suportados»
    "search_open_full_search_in_app": {"completa"},  # adjetivo/particípio: «Abrir pesquisa completa em %1$s»
    # --- privacy/backup strings added in TV-4b ---
    "settings_backup_saf_restored": {"vai"},        # "a aplicação vai recarregar" — 3rd person
    "privacy_wizard_subtitle": {"liga"},            # "o que liga à internet" — what connects
    "privacy_inv_search_detail": {"escreve", "escolhe", "sai"},  # você-forms / "sai o que escrever"
}

ALWAYS_RE = re.compile(r"\b(" + "|".join(ALWAYS_INFORMAL) + r")\b", re.IGNORECASE)
CANDIDATE_RE = re.compile(r"\b(" + "|".join(IMPERATIVE_CANDIDATES) + r")\b", re.IGNORECASE)


# Regexes tolerate attributes in any order and extra element content, so no
# entry shape escapes the scan.
STRING_RE = re.compile(r'<string\b[^>]*\bname="([^"]+)"[^>]*>(.*?)</string>', re.S)
PLURALS_RE = re.compile(r'<plurals\b[^>]*\bname="([^"]+)"[^>]*>(.*?)</plurals>', re.S)


def scan_file(path, failures, check_candidates):
    xml = path.read_text(encoding="utf-8")
    for m in STRING_RE.finditer(xml):
        key, value = m.group(1), m.group(2)
        for hit in ALWAYS_RE.finditer(value):
            failures.append("ALWAYS-INFORMAL '%s' in %s:%s" % (hit.group(0), path.name, key))
        if check_candidates:
            for hit in CANDIDATE_RE.finditer(value):
                form = hit.group(0).lower()
                if form in EXCEPTIONS.get(key, set()):
                    continue
                failures.append("IMPERATIVE-TU? '%s' in %s:%s: %r" % (hit.group(0), path.name, key, value[:90]))
    for m in PLURALS_RE.finditer(xml):
        key, body = m.group(1), m.group(2)
        for hit in ALWAYS_RE.finditer(body):
            failures.append("ALWAYS-INFORMAL '%s' in %s:plurals:%s" % (hit.group(0), path.name, key))
        if check_candidates:
            for hit in CANDIDATE_RE.finditer(body):
                form = hit.group(0).lower()
                if form in EXCEPTIONS.get(key, set()):
                    continue
                failures.append("IMPERATIVE-TU? '%s' in %s:plurals:%s" % (hit.group(0), path.name, key))


def main():
    failures = []
    # values-pt: full rules — unambiguous "tu" forms plus imperative candidates.
    scan_file(PT_STRINGS, failures, check_candidates=True)
    # values-pt-rBR: only the unambiguous class. Brazilian careful writing also uses
    # você, so teu/ti/queres-forms are wrong there too, but the imperative-candidate
    # list and the pt-PT EXCEPTIONS do not transfer to pt-BR usage; scanning them
    # would need a separate, reviewed exception list.
    br = PT_STRINGS.parent.parent / "values-pt-rBR" / "strings.xml"
    if br.exists():
        scan_file(br, failures, check_candidates=False)
    if failures:
        print("pt-PT informal 'tu' forms found (use você / imperative formal):")
        for f in failures:
            print("  -", f)
        print()
        print("If a flagged form is legitimate 3rd-person present, a noun or an")
        print("adjective, document it in EXCEPTIONS in tools/check_pt_formal.py.")
        return 1
    print("pt-PT formal-você check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
