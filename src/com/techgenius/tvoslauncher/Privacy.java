package com.techgenius.tvoslauncher;

import android.content.Context;

/**
 * The privacy switches of the home screen, shared by the setup wizard and the Privacy settings
 * page. Each id is one online function whose data leaves the device in the background; all of
 * them reuse the visibility/enable settings the features already had, so turning one off here
 * is exactly the same as turning it off in its own settings page.
 *
 * What leaves, per function (also documented in the Privacy page):
 *  weather   Open-Meteo (forecast + city search) and ipwho.is (coarse location from the IP,
 *            only when no city is chosen): the IP address and, for the forecast, coordinates.
 *  news      RTP / Noticias ao Minuto / CNN Portugal RSS feeds: the IP address, no query data.
 *  topmedia  Cinemeta (v3-cinemeta.strem.io) catalogues and images: the IP address.
 *  football  ESPN scoreboard APIs: the IP address and the chosen leagues.
 *  cinemas   Cinema listings sites and images: the IP address.
 *  bible     bible.com verse of the day: the IP address.
 *  prayer    api.aladhan.com: the coordinates of the chosen/detected city.
 */
final class Privacy {
    static final String WEATHER = "weather";
    static final String NEWS = "news";
    static final String TOP_MEDIA = "topmedia";
    static final String FOOTBALL = "football";
    static final String CINEMAS = "cinemas";
    static final String BIBLE = "bible";
    static final String PRAYER = "prayer";

    static final String[] ALL = {WEATHER, NEWS, TOP_MEDIA, FOOTBALL, CINEMAS, BIBLE, PRAYER};

    private Privacy() {
    }

    static boolean enabled(Context c, String id) {
        switch (id) {
            case WEATHER: return Weather.enabled(c);
            case NEWS: return HomeDashboard.isWidgetNewsEnabled(c);
            case TOP_MEDIA: return HomeDashboard.isWidgetTopMediaEnabled(c);
            case FOOTBALL: return HomeDashboard.isWidgetFootballEnabled(c);
            case CINEMAS: return HomeDashboard.isWidgetCinemasEnabled(c);
            case BIBLE: return HomeDashboard.isWidgetBibleEnabled(c);
            case PRAYER: return HomeDashboard.isWidgetPrayerEnabled(c);
            default: return false;
        }
    }

    static void setEnabled(Context c, String id, boolean en) {
        switch (id) {
            case WEATHER:
                Weather.prefs(c).edit().putBoolean(Weather.K_ENABLED, en).apply();
                Weather.changed(c);
                break;
            case NEWS: HomeDashboard.setWidgetNewsEnabled(c, en); break;
            case TOP_MEDIA: HomeDashboard.setWidgetTopMediaEnabled(c, en); break;
            case FOOTBALL: HomeDashboard.setWidgetFootballEnabled(c, en); break;
            case CINEMAS: HomeDashboard.setWidgetCinemasEnabled(c, en); break;
            case BIBLE: HomeDashboard.setWidgetBibleEnabled(c, en); break;
            case PRAYER: HomeDashboard.setWidgetPrayerEnabled(c, en); break;
            default: break;
        }
    }

    static String label(Context c, String id) {
        switch (id) {
            case WEATHER: return I18n.resourceString(c, R.string.text_weather);
            case NEWS: return I18n.resourceString(c, R.string.text_dash_news);
            case TOP_MEDIA: return I18n.resourceString(c, R.string.text_dash_top_media);
            case FOOTBALL: return I18n.resourceString(c, R.string.text_dash_football);
            case CINEMAS: return I18n.resourceString(c, R.string.text_dash_now_in_cinemas);
            case BIBLE: return I18n.resourceString(c, R.string.widget_bible_title);
            case PRAYER: return I18n.resourceString(c, R.string.text_dash_prayer_times);
            default: return id;
        }
    }

    /** One-line "service - what leaves" description for the inventory. */
    static String detail(Context c, String id) {
        switch (id) {
            case WEATHER: return I18n.resourceString(c, R.string.privacy_detail_weather);
            case NEWS: return I18n.resourceString(c, R.string.privacy_detail_news);
            case TOP_MEDIA: return I18n.resourceString(c, R.string.privacy_detail_topmedia);
            case FOOTBALL: return I18n.resourceString(c, R.string.privacy_detail_football);
            case CINEMAS: return I18n.resourceString(c, R.string.privacy_detail_cinemas);
            case BIBLE: return I18n.resourceString(c, R.string.privacy_detail_bible);
            case PRAYER: return I18n.resourceString(c, R.string.privacy_detail_prayer);
            default: return "";
        }
    }
}
