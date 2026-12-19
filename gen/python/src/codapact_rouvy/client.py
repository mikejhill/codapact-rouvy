"""Client generated from the library surface. Do not edit."""

# ruff: noqa: E501
from __future__ import annotations

import builtins
from collections.abc import Mapping, Sequence
from functools import cache
from importlib.resources import files
from os import PathLike
from typing import Any, cast

from codapact.runtime import (
    AuthProvider,
    Middleware,
    RuntimeClient,
    Transport,
    load_model,
)
from codapact.runtime.arguments import UNSET, Unset, call_args

from . import types as _t

PROTOCOLS: dict[str, Any] = {'rouvy-site': 'codapact_rouvy._site:Site'}
"""Custom protocol handlers (``module:attribute``) this client registers by default."""


@cache
def _model() -> Any:
    return load_model(files(__package__).joinpath("_model.json"))


class _AccountResource:
    """Operations under ``account``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def get_account(self) -> _t.AccountGetAccountResponse:
        """Get the signed-in rider: profile, notifications, friends, and enabled features."""
        return cast('_t.AccountGetAccountResponse', self._runtime.call('account_get_account', call_args({})))

    def get_settings(self) -> _t.AccountGetSettingsResponse:
        """Get profile settings: name, weight, height, units, privacy, and the values each field accepts."""
        return cast('_t.AccountGetSettingsResponse', self._runtime.call('account_get_settings', call_args({})))

    def update_profile(self, *, username: str, country_iso_code: str, gender: _t.AccountUpdateProfileBodyGender, timezone: str, language: str, current_username: str | Unset = UNSET, first_name: str | Unset = UNSET, last_name: str | Unset = UNSET, date_of_birth: str | Unset = UNSET) -> _t.ActionResult:
        """Replace the profile identity fields. A field that is left out may be cleared, so send every value."""
        return cast('_t.ActionResult', self._runtime.call('account_update_profile', call_args({}, {'body': {'current_username': current_username, 'username': username, 'first_name': first_name, 'last_name': last_name, 'country_iso_code': country_iso_code, 'gender': gender, 'date_of_birth': date_of_birth, 'timezone': timezone, 'language': language}}, required=frozenset({'body'}))))

    def update_body_metrics(self, *, weight: float, height: float, units: _t.AccountUpdateBodyMetricsBodyUnits) -> _t.ActionResult:
        """Set weight (kg), height (cm), and the unit system. ROUVY requires all three."""
        return cast('_t.ActionResult', self._runtime.call('account_update_body_metrics', call_args({}, {'body': {'weight': weight, 'height': height, 'units': units}}, required=frozenset({'body'}))))

    def update_privacy(self, *, privacy: _t.AccountUpdatePrivacyBodyPrivacy) -> _t.ActionResult:
        """Make the account public or private."""
        return cast('_t.ActionResult', self._runtime.call('account_update_privacy', call_args({}, {'body': {'privacy': privacy}}, required=frozenset({'body'}))))

    def upload_avatar(self, *, avatar: str | bytes | PathLike[str]) -> _t.ActionResult:
        """Replace the profile picture."""
        return cast('_t.ActionResult', self._runtime.call('account_upload_avatar', call_args({}, {'body': {'avatar': avatar}}, required=frozenset({'body'}))))

    def get_zones(self) -> _t.AccountGetZonesResponse:
        """Get FTP, maximum heart rate, and the training zones."""
        return cast('_t.AccountGetZonesResponse', self._runtime.call('account_get_zones', call_args({})))

    def update_zones(self, *, type_: _t.AccountUpdateZonesBodyType, zones: builtins.list[float], old_value: float | Unset = UNSET, value: float | Unset = UNSET, ftp_source: _t.AccountUpdateZonesBodyFtpSource | Unset = UNSET) -> _t.ActionResult:
        """Set FTP or maximum heart rate together with its zone limits (percent)."""
        return cast('_t.ActionResult', self._runtime.call('account_update_zones', call_args({}, {'body': {'type': type_, 'zones': zones, 'old_value': old_value, 'value': value, 'ftp_source': ftp_source}}, required=frozenset({'body'}))))

    def list_connected_apps(self) -> _t.AccountListConnectedAppsResponse:
        """List linked services such as Strava and Garmin, and apps with access to the account."""
        return cast('_t.AccountListConnectedAppsResponse', self._runtime.call('account_list_connected_apps', call_args({})))

    def connect_app(self, *, provider_id: str, redirect_url: str | Unset = UNSET) -> _t.ActionResult:
        """Start linking a service. The result holds the address where the rider gives consent."""
        return cast('_t.ActionResult', self._runtime.call('account_connect_app', call_args({'provider_id': provider_id}, {'body': {'redirect_url': redirect_url}})))

    def disconnect_app(self, *, provider_id: str, redirect_url: str | Unset = UNSET) -> _t.ActionResult:
        """Unlink a service."""
        return cast('_t.ActionResult', self._runtime.call('account_disconnect_app', call_args({'provider_id': provider_id, 'redirect_url': redirect_url})))

    def set_app_sync(self, *, provider_id: str, sync: bool) -> _t.ActionResult:
        """Turn automatic activity upload to a service on or off."""
        return cast('_t.ActionResult', self._runtime.call('account_set_app_sync', call_args({'provider_id': provider_id}, {'body': {'sync': sync}}, required=frozenset({'body'}))))

    def set_app_description(self, *, provider_id: str, generate_description: bool) -> _t.ActionResult:
        """Turn generated activity descriptions for a service on or off."""
        return cast('_t.ActionResult', self._runtime.call('account_set_app_description', call_args({'provider_id': provider_id}, {'body': {'generate_description': generate_description}}, required=frozenset({'body'}))))

    def revoke_external_app(self, *, grant_id: str) -> _t.ActionResult:
        """Revoke an external app's access to the account."""
        return cast('_t.ActionResult', self._runtime.call('account_revoke_external_app', call_args({'grant_id': grant_id})))

    def list_connected_devices(self) -> _t.AccountListConnectedDevicesResponse:
        """List devices signed in to the account."""
        return cast('_t.AccountListConnectedDevicesResponse', self._runtime.call('account_list_connected_devices', call_args({})))

    def remove_device(self, *, device_id: str) -> _t.ActionResult:
        """Sign a device out of the account."""
        return cast('_t.ActionResult', self._runtime.call('account_remove_device', call_args({'device_id': device_id})))

    def get_notification_settings(self) -> _t.AccountGetNotificationSettingsResponse:
        """Get notification settings and muted riders."""
        return cast('_t.AccountGetNotificationSettingsResponse', self._runtime.call('account_get_notification_settings', call_args({})))

    def mark_notifications_seen(self, *, notification_ids: builtins.list[str]) -> _t.ActionResult:
        """Mark notifications as seen."""
        return cast('_t.ActionResult', self._runtime.call('account_mark_notifications_seen', call_args({}, {'body': {'notification_ids': notification_ids}}, required=frozenset({'body'}))))

    def mute_user(self, *, muted_uid: str) -> _t.ActionResult:
        """Mute a rider's event invitations."""
        return cast('_t.ActionResult', self._runtime.call('account_mute_user', call_args({'muted_uid': muted_uid})))

    def unmute_user(self, *, muted_uid: str) -> _t.ActionResult:
        """Unmute a rider."""
        return cast('_t.ActionResult', self._runtime.call('account_unmute_user', call_args({'muted_uid': muted_uid})))

    def import_career_data(self, *, units: _t.AccountImportCareerDataBodyUnits, total_distance: float, total_elevation: float, screenshot: str | bytes | PathLike[str]) -> _t.ActionResult:
        """Send career totals from another platform for review, with a screenshot (3 MB at most)."""
        return cast('_t.ActionResult', self._runtime.call('account_import_career_data', call_args({}, {'body': {'units': units, 'total_distance': total_distance, 'total_elevation': total_elevation, 'screenshot': screenshot}}, required=frozenset({'body'}))))

class _ActivitiesResource:
    """Operations under ``activities``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def get_feed(self) -> _t.ActivitiesGetFeedResponse:
        """Get the home feed: recent activities, career, training insights, and statistics."""
        return cast('_t.ActivitiesGetFeedResponse', self._runtime.call('activities_get_feed', call_args({})))

    def list_feed_activities(self, *, activities: str | Unset = UNSET, offset: int | Unset = UNSET) -> _t.ActivitiesListFeedActivitiesResponse:
        """List more feed activities. `activities` is the feed filter, such as `all`."""
        return cast('_t.ActivitiesListFeedActivitiesResponse', self._runtime.call('activities_list_feed_activities', call_args({'activities': activities, 'offset': offset})))

    def list_activities(self, *, offset: int | Unset = UNSET, title_search: str | Unset = UNSET, firebase_uid: str | Unset = UNSET) -> _t.ActivitiesListActivitiesResponse:
        """List indoor activities, newest first, 15 at a time."""
        return cast('_t.ActivitiesListActivitiesResponse', self._runtime.call('activities_list_activities', call_args({'offset': offset, 'title_search': title_search, 'firebase_uid': firebase_uid})))

    def list_outdoor_activities(self, *, offset: int | Unset = UNSET, firebase_uid: str | Unset = UNSET) -> _t.ActivitiesListOutdoorActivitiesResponse:
        """List outdoor activities, newest first, 15 at a time."""
        return cast('_t.ActivitiesListOutdoorActivitiesResponse', self._runtime.call('activities_list_outdoor_activities', call_args({'offset': offset, 'firebase_uid': firebase_uid})))

    def get_activity(self, *, id: str) -> _t.ActivitiesGetActivityResponse:
        """Get one activity with its time series, laps, and segments."""
        return cast('_t.ActivitiesGetActivityResponse', self._runtime.call('activities_get_activity', call_args({'id': id})))

    def get_month_stats(self, *, year: int, month: int) -> builtins.dict[str, _t.WeekStats]:
        """Get weekly totals for a month."""
        return cast('builtins.dict[str, _t.WeekStats]', self._runtime.call('activities_get_month_stats', call_args({'year': year, 'month': month})))

    def delete_activity(self, *, activity_id: str) -> _t.ActionResult:
        """Delete an activity. This cannot be undone."""
        return cast('_t.ActionResult', self._runtime.call('activities_delete_activity', call_args({'activity_id': activity_id})))

    def share_activity(self, *, activity_id: str, provider_id: str) -> _t.ActionResult:
        """Upload an activity to a linked service."""
        return cast('_t.ActionResult', self._runtime.call('activities_share_activity', call_args({'activity_id': activity_id}, {'body': {'provider_id': provider_id}}, required=frozenset({'body'}))))

    def download_images(self, *, id: str, filename: str) -> str | bytes | PathLike[str]:
        """
        Download an activity's pictures as a ZIP file.

        Mapped from the site's code; its answer has not been observed.
        """
        return cast('str | bytes | PathLike[str]', self._runtime.call('activities_download_images', call_args({'id': id, 'filename': filename})))

class _AssistantResource:
    """Operations under ``assistant``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def ask_assistant(self, *, message: str) -> _t.ActionResult:
        """Ask ROUVY's support assistant."""
        return cast('_t.ActionResult', self._runtime.call('assistant_ask_assistant', call_args({}, {'body': {'message': message}}, required=frozenset({'body'}))))

    def clear_assistant(self) -> _t.ActionResult:
        """Forget the conversation with the support assistant."""
        return cast('_t.ActionResult', self._runtime.call('assistant_clear_assistant', call_args({})))

class _CalendarResource:
    """Operations under ``calendar``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def get_calendar(self, *, year: int | Unset = UNSET, month: int | Unset = UNSET, week: int | Unset = UNSET) -> _t.CalendarGetCalendarResponse:
        """Get the training calendar: planned and finished entries, and suggestions."""
        return cast('_t.CalendarGetCalendarResponse', self._runtime.call('calendar_get_calendar', call_args({'year': year, 'month': month, 'week': week})))

    def list_scheduled_entries(self, *, current_year: int, current_month: int) -> _t.CalendarListScheduledEntriesResponse:
        """List a month's planned entries."""
        return cast('_t.CalendarListScheduledEntriesResponse', self._runtime.call('calendar_list_scheduled_entries', call_args({'current_year': current_year, 'current_month': current_month})))

    def create_entry(self, *, entity_type: _t.CalendarCreateEntryBodyEntityType, entity_id: str, schedule_at: str) -> _t.ActionResult:
        """Plan a route or workout."""
        return cast('_t.ActionResult', self._runtime.call('calendar_create_entry', call_args({}, {'body': {'entity_type': entity_type, 'entity_id': entity_id, 'schedule_at': schedule_at}}, required=frozenset({'body'}))))

    def search_items(self, *, search_query: str, search_type: _t.CalendarSearchItemsSearchType) -> _t.CalendarSearchItemsResponse:
        """Search routes or workouts to plan."""
        return cast('_t.CalendarSearchItemsResponse', self._runtime.call('calendar_search_items', call_args({'search_query': search_query, 'search_type': search_type})))

    def reschedule_entry(self, *, calendar_entry_uid: str, new_schedule_at: str, current_schedule_at: str | Unset = UNSET, time_offset_ms: int | Unset = UNSET) -> _t.ActionResult:
        """Move a planned entry to another time."""
        return cast('_t.ActionResult', self._runtime.call('calendar_reschedule_entry', call_args({'calendar_entry_uid': calendar_entry_uid}, {'body': {'new_schedule_at': new_schedule_at, 'current_schedule_at': current_schedule_at, 'time_offset_ms': time_offset_ms}}, required=frozenset({'body'}))))

    def delete_entry(self, *, calendar_entry_uid: str) -> _t.ActionResult:
        """Remove a planned entry."""
        return cast('_t.ActionResult', self._runtime.call('calendar_delete_entry', call_args({'calendar_entry_uid': calendar_entry_uid})))

class _ChallengesResource:
    """Operations under ``challenges``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def get_challenges_home(self) -> _t.ChallengesGetChallengesHomeResponse:
        """Get the challenges page: available, long-term, club, and finished challenges."""
        return cast('_t.ChallengesGetChallengesHomeResponse', self._runtime.call('challenges_get_challenges_home', call_args({})))

    def list_challenges(self, *, status: _t.ChallengesListChallengesStatus) -> _t.ChallengesListChallengesResponse:
        """List challenges by status."""
        return cast('_t.ChallengesListChallengesResponse', self._runtime.call('challenges_list_challenges', call_args({'status': status})))

    def get_challenge(self, *, id: str) -> _t.ChallengesGetChallengeResponse:
        """Get one challenge."""
        return cast('_t.ChallengesGetChallengeResponse', self._runtime.call('challenges_get_challenge', call_args({'id': id})))

    def get_results(self, *, id: str, category: _t.ChallengesGetResultsCategory | Unset = UNSET, age_group: _t.ChallengesGetResultsAgeGroup | Unset = UNSET, friends_only: bool | Unset = UNSET, page: int | Unset = UNSET) -> _t.ChallengesGetResultsResponse:
        """Get a challenge's results."""
        return cast('_t.ChallengesGetResultsResponse', self._runtime.call('challenges_get_results', call_args({'id': id, 'category': category, 'age_group': age_group, 'friends_only': friends_only, 'page': page})))

    def join_challenge(self, *, id: str) -> _t.ActionResult:
        """Join a challenge."""
        return cast('_t.ActionResult', self._runtime.call('challenges_join_challenge', call_args({'id': id})))

    def leave_challenge(self, *, id: str) -> _t.ActionResult:
        """Leave a challenge."""
        return cast('_t.ActionResult', self._runtime.call('challenges_leave_challenge', call_args({'id': id})))

    def get_long_term_challenge(self, *, slug: str) -> _t.ChallengesGetLongTermChallengeResponse:
        """Get a long-term challenge and its stages."""
        return cast('_t.ChallengesGetLongTermChallengeResponse', self._runtime.call('challenges_get_long_term_challenge', call_args({'slug': slug})))

    def join_long_term_challenge(self, *, slug: str) -> _t.ActionResult:
        """Join a long-term challenge."""
        return cast('_t.ActionResult', self._runtime.call('challenges_join_long_term_challenge', call_args({'slug': slug})))

    def get_community_challenge(self) -> builtins.dict[str, Any]:
        """Get the community challenge."""
        return cast('builtins.dict[str, Any]', self._runtime.call('challenges_get_community_challenge', call_args({})))

    def list_community_contributors(self, *, category: _t.ChallengesListCommunityContributorsCategory | Unset = UNSET, age_group: _t.ChallengesListCommunityContributorsAgeGroup | Unset = UNSET, friends_only: bool | Unset = UNSET, page: int | Unset = UNSET) -> _t.ChallengesListCommunityContributorsResponse:
        """List riders by their contribution to the community challenge."""
        return cast('_t.ChallengesListCommunityContributorsResponse', self._runtime.call('challenges_list_community_contributors', call_args({'category': category, 'age_group': age_group, 'friends_only': friends_only, 'page': page})))

    def join_community_challenge(self) -> _t.ActionResult:
        """Join the community challenge."""
        return cast('_t.ActionResult', self._runtime.call('challenges_join_community_challenge', call_args({})))

    def get_club_challenge(self, *, id: str) -> _t.ChallengesGetClubChallengeResponse:
        """Get a club challenge and your club's progress."""
        return cast('_t.ChallengesGetClubChallengeResponse', self._runtime.call('challenges_get_club_challenge', call_args({'id': id})))

    def list_club_challenge_members(self, *, id: str) -> builtins.dict[str, Any]:
        """List club members in a club challenge."""
        return cast('builtins.dict[str, Any]', self._runtime.call('challenges_list_club_challenge_members', call_args({'id': id})))

    def pick_club_challenge_route(self, *, id: str, route_id: str) -> _t.ActionResult:
        """Pick a route in a club challenge."""
        return cast('_t.ActionResult', self._runtime.call('challenges_pick_club_challenge_route', call_args({'id': id, 'route_id': route_id})))

    def release_club_challenge_route(self, *, id: str, route_id: str) -> _t.ActionResult:
        """Release a route in a club challenge."""
        return cast('_t.ActionResult', self._runtime.call('challenges_release_club_challenge_route', call_args({'id': id, 'route_id': route_id})))

    def finish_club_challenge_picks(self, *, id: str) -> _t.ActionResult:
        """Mark your picks in a club challenge as done."""
        return cast('_t.ActionResult', self._runtime.call('challenges_finish_club_challenge_picks', call_args({'id': id})))

    def poke_club_member(self, *, id: str, target_uid: str) -> _t.ActionResult:
        """Remind a club member to pick a route."""
        return cast('_t.ActionResult', self._runtime.call('challenges_poke_club_member', call_args({'id': id, 'target_uid': target_uid})))

class _CommunityResource:
    """Operations under ``community``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def get_voting(self) -> _t.CommunityGetVotingResponse:
        """Get the current and past community polls."""
        return cast('_t.CommunityGetVotingResponse', self._runtime.call('community_get_voting', call_args({})))

    def vote(self, *, poll_id: str, option_id: str) -> _t.ActionResult:
        """Vote in a community poll."""
        return cast('_t.ActionResult', self._runtime.call('community_vote', call_args({'poll_id': poll_id}, {'body': {'option_id': option_id}}, required=frozenset({'body'}))))

    def hide_poll(self, *, poll_id: str) -> _t.ActionResult:
        """Hide a poll's banner."""
        return cast('_t.ActionResult', self._runtime.call('community_hide_poll', call_args({'poll_id': poll_id})))

    def get_explore(self) -> _t.CommunityGetExploreResponse:
        """Get the page that introduces ROUVY features."""
        return cast('_t.CommunityGetExploreResponse', self._runtime.call('community_get_explore', call_args({})))

    def get_content_previews(self, *, refs: builtins.list[str]) -> _t.CommunityGetContentPreviewsResponse:
        """Get titles and pictures for references such as `route:317424`."""
        return cast('_t.CommunityGetContentPreviewsResponse', self._runtime.call('community_get_content_previews', call_args({'refs': refs})))

class _EventsResource:
    """Operations under ``events``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def get_events_home(self) -> _t.EventsGetEventsHomeResponse:
        """Get the events page: current, upcoming, joined, and featured events."""
        return cast('_t.EventsGetEventsHomeResponse', self._runtime.call('events_get_events_home', call_args({})))

    def create_event(self, *, route_id: str, title: str, type_: _t.EventsCreateEventBodyType, accessibility: _t.EventsCreateEventBodyAccessibility, date_time_local: str, date_time_offset: int, laps_count: int | Unset = UNSET, is_multilap: bool | Unset = UNSET, disable_drafting: bool | Unset = UNSET, smart_trainers_only: bool | Unset = UNSET) -> _t.ActionResult:
        """Create an event on a route."""
        return cast('_t.ActionResult', self._runtime.call('events_create_event', call_args({}, {'body': {'route_id': route_id, 'title': title, 'type': type_, 'accessibility': accessibility, 'date_time_local': date_time_local, 'date_time_offset': date_time_offset, 'laps_count': laps_count, 'is_multilap': is_multilap, 'disable_drafting': disable_drafting, 'smart_trainers_only': smart_trainers_only}}, required=frozenset({'body'}))))

    def search_events(self, *, search_query: str | Unset = UNSET, non_drafting: bool | Unset = UNSET, official: bool | Unset = UNSET, smart_trainers_only: bool | Unset = UNSET, joined: bool | Unset = UNSET, date_range: str | Unset = UNSET, date_from: str | Unset = UNSET, time_from: str | Unset = UNSET, date_to: str | Unset = UNSET, time_to: str | Unset = UNSET, created_by_friends_of: bool | Unset = UNSET, created_by_self: bool | Unset = UNSET, created_by: builtins.list[str] | Unset = UNSET, offset: int | Unset = UNSET) -> _t.EventsSearchEventsResponse:
        """Search events."""
        return cast('_t.EventsSearchEventsResponse', self._runtime.call('events_search_events', call_args({'search_query': search_query, 'non_drafting': non_drafting, 'official': official, 'smart_trainers_only': smart_trainers_only, 'joined': joined, 'date_range': date_range, 'date_from': date_from, 'time_from': time_from, 'date_to': date_to, 'time_to': time_to, 'created_by_friends_of': created_by_friends_of, 'created_by_self': created_by_self, 'created_by': created_by, 'offset': offset})))

    def get_event(self, *, event_id: str) -> _t.EventsGetEventResponse:
        """Get one event."""
        return cast('_t.EventsGetEventResponse', self._runtime.call('events_get_event', call_args({'event_id': event_id})))

    def get_leaderboard(self, *, event_id: str, category: _t.EventsGetLeaderboardCategory | Unset = UNSET, age_group: _t.EventsGetLeaderboardAgeGroup | Unset = UNSET, friends_only: bool | Unset = UNSET, page: int | Unset = UNSET) -> _t.EventsGetLeaderboardResponse:
        """Get an event's results."""
        return cast('_t.EventsGetLeaderboardResponse', self._runtime.call('events_get_leaderboard', call_args({'event_id': event_id, 'category': category, 'age_group': age_group, 'friends_only': friends_only, 'page': page})))

    def list_registrations(self, *, event_id: str) -> _t.EventsListRegistrationsResponse:
        """List the riders registered for an event."""
        return cast('_t.EventsListRegistrationsResponse', self._runtime.call('events_list_registrations', call_args({'event_id': event_id})))

    def get_event_rider_detail(self, *, event_session_id: str) -> _t.EventsGetEventRiderDetailResponse:
        """Get your own state for an event."""
        return cast('_t.EventsGetEventRiderDetailResponse', self._runtime.call('events_get_event_rider_detail', call_args({'event_session_id': event_session_id})))

    def join_event(self, *, event_id: str) -> _t.ActionResult:
        """Register for an event."""
        return cast('_t.ActionResult', self._runtime.call('events_join_event', call_args({'event_id': event_id})))

    def leave_event(self, *, event_id: str) -> _t.ActionResult:
        """Withdraw from an event."""
        return cast('_t.ActionResult', self._runtime.call('events_leave_event', call_args({'event_id': event_id})))

    def set_leader(self, *, event_id: str, firebase_uid: str) -> _t.ActionResult:
        """Make a rider the leader of your event."""
        return cast('_t.ActionResult', self._runtime.call('events_set_leader', call_args({'event_id': event_id}, {'body': {'firebase_uid': firebase_uid}}, required=frozenset({'body'}))))

    def get_event_options(self, *, route_id: str | Unset = UNSET) -> _t.EventsGetEventOptionsResponse:
        """Get the values the event editor accepts."""
        return cast('_t.EventsGetEventOptionsResponse', self._runtime.call('events_get_event_options', call_args({'route_id': route_id})))

    def update_event(self, *, session_id: str, route_id: str, title: str, type_: _t.EventsUpdateEventBodyType, accessibility: _t.EventsUpdateEventBodyAccessibility, date_time_local: str, date_time_offset: int, laps_count: int | Unset = UNSET, is_multilap: bool | Unset = UNSET, disable_drafting: bool | Unset = UNSET, smart_trainers_only: bool | Unset = UNSET) -> _t.ActionResult:
        """Replace the settings of an event you created."""
        return cast('_t.ActionResult', self._runtime.call('events_update_event', call_args({'session_id': session_id}, {'body': {'route_id': route_id, 'title': title, 'type': type_, 'accessibility': accessibility, 'date_time_local': date_time_local, 'date_time_offset': date_time_offset, 'laps_count': laps_count, 'is_multilap': is_multilap, 'disable_drafting': disable_drafting, 'smart_trainers_only': smart_trainers_only}}, required=frozenset({'body'}))))

    def delete_event(self, *, session_id: str) -> _t.ActionResult:
        """Delete an event you created. This cannot be undone."""
        return cast('_t.ActionResult', self._runtime.call('events_delete_event', call_args({'session_id': session_id})))

    def invite_rider(self, *, session_id: str, uid: str) -> _t.ActionResult:
        """Invite a rider to your event."""
        return cast('_t.ActionResult', self._runtime.call('events_invite_rider', call_args({'session_id': session_id}, {'body': {'uid': uid}}, required=frozenset({'body'}))))

    def invite_all_friends(self, *, session_id: str) -> _t.ActionResult:
        """Invite all friends to your event."""
        return cast('_t.ActionResult', self._runtime.call('events_invite_all_friends', call_args({'session_id': session_id})))

    def share_with_club(self, *, session_id: str, invite_members: bool, post_to_feed: bool) -> _t.ActionResult:
        """Share your event with your club."""
        return cast('_t.ActionResult', self._runtime.call('events_share_with_club', call_args({'session_id': session_id}, {'body': {'invite_members': invite_members, 'post_to_feed': post_to_feed}}, required=frozenset({'body'}))))

    def accept_invitation(self, *, invitation_id: str, session_id: str) -> _t.ActionResult:
        """Accept an event invitation."""
        return cast('_t.ActionResult', self._runtime.call('events_accept_invitation', call_args({'invitation_id': invitation_id}, {'body': {'session_id': session_id}}, required=frozenset({'body'}))))

    def decline_invitation(self, *, invitation_id: str) -> _t.ActionResult:
        """Decline an event invitation."""
        return cast('_t.ActionResult', self._runtime.call('events_decline_invitation', call_args({'invitation_id': invitation_id})))

    def download_activities(self, *, id: str) -> str | bytes | PathLike[str]:
        """
        Download the activities of an event you organized.

        Mapped from the site's code; its answer has not been observed.
        """
        return cast('str | bytes | PathLike[str]', self._runtime.call('events_download_activities', call_args({'id': id})))

class _FriendsResource:
    """Operations under ``friends``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def get_friends(self) -> _t.FriendsGetFriendsResponse:
        """Get friends, friend requests, and event invitations."""
        return cast('_t.FriendsGetFriendsResponse', self._runtime.call('friends_get_friends', call_args({})))

    def list_friends(self, *, offset: int | Unset = UNSET) -> _t.FriendsListFriendsResponse:
        """List friends, a page at a time."""
        return cast('_t.FriendsListFriendsResponse', self._runtime.call('friends_list_friends', call_args({'offset': offset})))

    def search_users(self, *, query: str, offset: int | Unset = UNSET) -> _t.FriendsSearchUsersResponse:
        """Find riders by name (3 characters at least)."""
        return cast('_t.FriendsSearchUsersResponse', self._runtime.call('friends_search_users', call_args({'query': query, 'offset': offset})))

    def send_request(self, *, friend_id: str, username: str | Unset = UNSET) -> _t.ActionResult:
        """Send a friend request."""
        return cast('_t.ActionResult', self._runtime.call('friends_send_request', call_args({'friend_id': friend_id}, {'body': {'username': username}})))

    def accept_request(self, *, request_id: str, friend_id: str) -> _t.ActionResult:
        """Accept a friend request."""
        return cast('_t.ActionResult', self._runtime.call('friends_accept_request', call_args({'request_id': request_id}, {'body': {'friend_id': friend_id}}, required=frozenset({'body'}))))

    def decline_request(self, *, request_id: str) -> _t.ActionResult:
        """Decline a friend request."""
        return cast('_t.ActionResult', self._runtime.call('friends_decline_request', call_args({'request_id': request_id})))

    def remove_friend(self, *, friend_id: str) -> _t.ActionResult:
        """Remove a friend."""
        return cast('_t.ActionResult', self._runtime.call('friends_remove_friend', call_args({'friend_id': friend_id})))

class _GroupsResource:
    """Operations under ``groups``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def get_social_home(self) -> _t.GroupsGetSocialHomeResponse:
        """Get your club and communities, and suggestions."""
        return cast('_t.GroupsGetSocialHomeResponse', self._runtime.call('groups_get_social_home', call_args({})))

    def search_clubs(self, *, search: str | Unset = UNSET, offset: int | Unset = UNSET) -> _t.GroupsSearchClubsResponse:
        """Search clubs."""
        return cast('_t.GroupsSearchClubsResponse', self._runtime.call('groups_search_clubs', call_args({'search': search, 'offset': offset})))

    def get_club(self, *, id: str) -> _t.GroupsGetClubResponse:
        """Get a club with its posts and permissions."""
        return cast('_t.GroupsGetClubResponse', self._runtime.call('groups_get_club', call_args({'id': id})))

    def update_club(self, *, id: str, name: str, tag: str, description: str, access: _t.GroupsUpdateClubBodyAccess, country: str | Unset = UNSET, recruiting: bool | Unset = UNSET, focus: str | Unset = UNSET, wkg: str | Unset = UNSET, riding_time: str | Unset = UNSET) -> _t.ActionResult:
        """Replace a club's details."""
        return cast('_t.ActionResult', self._runtime.call('groups_update_club', call_args({'id': id}, {'body': {'name': name, 'tag': tag, 'description': description, 'access': access, 'country': country, 'recruiting': recruiting, 'focus': focus, 'wkg': wkg, 'riding_time': riding_time}}, required=frozenset({'body'}))))

    def list_club_members(self, *, id: str) -> _t.GroupsListClubMembersResponse:
        """List a club's members and requests."""
        return cast('_t.GroupsListClubMembersResponse', self._runtime.call('groups_list_club_members', call_args({'id': id})))

    def set_club_member_role(self, *, id: str, user_id: str, role: _t.GroupsSetClubMemberRoleBodyRole) -> _t.ActionResult:
        """Change a club member's role."""
        return cast('_t.ActionResult', self._runtime.call('groups_set_club_member_role', call_args({'id': id, 'user_id': user_id}, {'body': {'role': role}}, required=frozenset({'body'}))))

    def remove_club_member(self, *, id: str, user_id: str) -> _t.ActionResult:
        """Remove a member from a club."""
        return cast('_t.ActionResult', self._runtime.call('groups_remove_club_member', call_args({'id': id, 'user_id': user_id})))

    def block_club_member(self, *, id: str, user_id: str) -> _t.ActionResult:
        """Remove a member from a club and keep them out."""
        return cast('_t.ActionResult', self._runtime.call('groups_block_club_member', call_args({'id': id, 'user_id': user_id})))

    def unblock_club_member(self, *, id: str, user_id: str) -> _t.ActionResult:
        """Let a blocked rider join a club again."""
        return cast('_t.ActionResult', self._runtime.call('groups_unblock_club_member', call_args({'id': id, 'user_id': user_id})))

    def accept_club_request(self, *, id: str, request_id: str) -> _t.ActionResult:
        """Accept a request to join a club."""
        return cast('_t.ActionResult', self._runtime.call('groups_accept_club_request', call_args({'id': id, 'request_id': request_id})))

    def decline_club_request(self, *, id: str, request_id: str) -> _t.ActionResult:
        """Decline a request to join a club."""
        return cast('_t.ActionResult', self._runtime.call('groups_decline_club_request', call_args({'id': id, 'request_id': request_id})))

    def search_communities(self, *, search: str | Unset = UNSET, offset: int | Unset = UNSET) -> _t.GroupsSearchCommunitiesResponse:
        """Search communities."""
        return cast('_t.GroupsSearchCommunitiesResponse', self._runtime.call('groups_search_communities', call_args({'search': search, 'offset': offset})))

    def get_community(self, *, id: str) -> _t.GroupsGetCommunityResponse:
        """Get a community with its posts and permissions."""
        return cast('_t.GroupsGetCommunityResponse', self._runtime.call('groups_get_community', call_args({'id': id})))

    def update_community(self, *, id: str, name: str, description: str, feed_settings: str | Unset = UNSET) -> _t.ActionResult:
        """Replace a community's details."""
        return cast('_t.ActionResult', self._runtime.call('groups_update_community', call_args({'id': id}, {'body': {'name': name, 'description': description, 'feed_settings': feed_settings}}, required=frozenset({'body'}))))

    def list_community_members(self, *, id: str) -> _t.GroupsListCommunityMembersResponse:
        """List a community's members and requests."""
        return cast('_t.GroupsListCommunityMembersResponse', self._runtime.call('groups_list_community_members', call_args({'id': id})))

    def set_community_member_role(self, *, id: str, user_id: str, role: _t.GroupsSetCommunityMemberRoleBodyRole) -> _t.ActionResult:
        """Change a community member's role."""
        return cast('_t.ActionResult', self._runtime.call('groups_set_community_member_role', call_args({'id': id, 'user_id': user_id}, {'body': {'role': role}}, required=frozenset({'body'}))))

    def remove_community_member(self, *, id: str, user_id: str) -> _t.ActionResult:
        """Remove a member from a community."""
        return cast('_t.ActionResult', self._runtime.call('groups_remove_community_member', call_args({'id': id, 'user_id': user_id})))

    def block_community_member(self, *, id: str, user_id: str) -> _t.ActionResult:
        """Remove a member from a community and keep them out."""
        return cast('_t.ActionResult', self._runtime.call('groups_block_community_member', call_args({'id': id, 'user_id': user_id})))

    def unblock_community_member(self, *, id: str, user_id: str) -> _t.ActionResult:
        """Let a blocked rider join a community again."""
        return cast('_t.ActionResult', self._runtime.call('groups_unblock_community_member', call_args({'id': id, 'user_id': user_id})))

    def accept_community_request(self, *, id: str, request_id: str) -> _t.ActionResult:
        """Accept a request to join a community."""
        return cast('_t.ActionResult', self._runtime.call('groups_accept_community_request', call_args({'id': id, 'request_id': request_id})))

    def decline_community_request(self, *, id: str, request_id: str) -> _t.ActionResult:
        """Decline a request to join a community."""
        return cast('_t.ActionResult', self._runtime.call('groups_decline_community_request', call_args({'id': id, 'request_id': request_id})))

    def get_club_leaderboard(self, *, id: str) -> _t.GroupsGetClubLeaderboardResponse:
        """Get a club's member leaderboard."""
        return cast('_t.GroupsGetClubLeaderboardResponse', self._runtime.call('groups_get_club_leaderboard', call_args({'id': id})))

    def set_club_logo(self, *, id: str, image: str | bytes | PathLike[str]) -> _t.ActionResult:
        """Replace a club's logo."""
        return cast('_t.ActionResult', self._runtime.call('groups_set_club_logo', call_args({'id': id}, {'body': {'image': image}}, required=frozenset({'body'}))))

    def remove_club_logo(self, *, id: str) -> _t.ActionResult:
        """Remove a club's logo."""
        return cast('_t.ActionResult', self._runtime.call('groups_remove_club_logo', call_args({'id': id})))

    def set_community_logo(self, *, id: str, logo: str | bytes | PathLike[str]) -> _t.ActionResult:
        """Replace a community's logo."""
        return cast('_t.ActionResult', self._runtime.call('groups_set_community_logo', call_args({'id': id}, {'body': {'logo': logo}}, required=frozenset({'body'}))))

    def remove_community_logo(self, *, id: str) -> _t.ActionResult:
        """Remove a community's logo."""
        return cast('_t.ActionResult', self._runtime.call('groups_remove_community_logo', call_args({'id': id})))

    def set_community_cover(self, *, id: str, cover_image: str | bytes | PathLike[str]) -> _t.ActionResult:
        """Replace a community's cover picture."""
        return cast('_t.ActionResult', self._runtime.call('groups_set_community_cover', call_args({'id': id}, {'body': {'cover_image': cover_image}}, required=frozenset({'body'}))))

    def remove_community_cover(self, *, id: str) -> _t.ActionResult:
        """Remove a community's cover picture."""
        return cast('_t.ActionResult', self._runtime.call('groups_remove_community_cover', call_args({'id': id})))

    def get_club_draft(self) -> _t.GroupsGetClubDraftResponse:
        """Get the saved draft of a new club."""
        return cast('_t.GroupsGetClubDraftResponse', self._runtime.call('groups_get_club_draft', call_args({})))

    def save_club_draft(self, *, name: str, tag: str, description: str, access: _t.GroupsSaveClubDraftBodyAccess, country: str | Unset = UNSET, recruiting: bool | Unset = UNSET, focus: str | Unset = UNSET, wkg: str | Unset = UNSET, riding_time: str | Unset = UNSET) -> _t.ActionResult:
        """Save the details of a new club. Nothing is created yet."""
        return cast('_t.ActionResult', self._runtime.call('groups_save_club_draft', call_args({}, {'body': {'name': name, 'tag': tag, 'description': description, 'access': access, 'country': country, 'recruiting': recruiting, 'focus': focus, 'wkg': wkg, 'riding_time': riding_time}}, required=frozenset({'body'}))))

    def create_club(self, *, force: bool | Unset = UNSET) -> _t.ActionResult:
        """Create the club from its draft. This spends coins."""
        return cast('_t.ActionResult', self._runtime.call('groups_create_club', call_args({}, {'body': {'force': force}})))

    def get_community_draft(self) -> _t.GroupsGetCommunityDraftResponse:
        """Get the saved draft of a new community."""
        return cast('_t.GroupsGetCommunityDraftResponse', self._runtime.call('groups_get_community_draft', call_args({})))

    def save_community_draft(self, *, name: str, description: str, feed_settings: str | Unset = UNSET) -> _t.ActionResult:
        """Save the details of a new community. Nothing is created yet."""
        return cast('_t.ActionResult', self._runtime.call('groups_save_community_draft', call_args({}, {'body': {'name': name, 'description': description, 'feed_settings': feed_settings}}, required=frozenset({'body'}))))

    def create_community(self) -> _t.ActionResult:
        """Create the community from its draft. This spends coins."""
        return cast('_t.ActionResult', self._runtime.call('groups_create_community', call_args({})))

    def get_membership_conflict(self) -> _t.GroupsGetMembershipConflictResponse:
        """Check whether a club membership stops you from joining another club."""
        return cast('_t.GroupsGetMembershipConflictResponse', self._runtime.call('groups_get_membership_conflict', call_args({})))

    def join_group(self, *, group_id: str, group_type: _t.GroupsJoinGroupBodyGroupType, force_join: bool | Unset = UNSET) -> _t.ActionResult:
        """Join an open club or community. `forceJoin` leaves your current club first."""
        return cast('_t.ActionResult', self._runtime.call('groups_join_group', call_args({'group_id': group_id}, {'body': {'group_type': group_type, 'force_join': force_join}}, required=frozenset({'body'}))))

    def request_membership(self, *, group_id: str, group_type: _t.GroupsRequestMembershipBodyGroupType, force_join: bool | Unset = UNSET) -> _t.ActionResult:
        """Ask to join a club or community."""
        return cast('_t.ActionResult', self._runtime.call('groups_request_membership', call_args({'group_id': group_id}, {'body': {'group_type': group_type, 'force_join': force_join}}, required=frozenset({'body'}))))

    def cancel_membership_request(self, *, group_id: str, group_type: _t.GroupsCancelMembershipRequestBodyGroupType, request_id: str | Unset = UNSET) -> _t.ActionResult:
        """Cancel your request to join."""
        return cast('_t.ActionResult', self._runtime.call('groups_cancel_membership_request', call_args({'group_id': group_id}, {'body': {'group_type': group_type, 'request_id': request_id}}, required=frozenset({'body'}))))

    def accept_group_invitation(self, *, group_id: str, group_type: _t.GroupsAcceptGroupInvitationBodyGroupType, request_id: str, force_join: bool | Unset = UNSET) -> _t.ActionResult:
        """Accept an invitation to a club or community."""
        return cast('_t.ActionResult', self._runtime.call('groups_accept_group_invitation', call_args({'group_id': group_id}, {'body': {'group_type': group_type, 'request_id': request_id, 'force_join': force_join}}, required=frozenset({'body'}))))

    def decline_group_invitation(self, *, group_id: str, group_type: _t.GroupsDeclineGroupInvitationBodyGroupType, request_id: str) -> _t.ActionResult:
        """Decline an invitation to a club or community."""
        return cast('_t.ActionResult', self._runtime.call('groups_decline_group_invitation', call_args({'group_id': group_id}, {'body': {'group_type': group_type, 'request_id': request_id}}, required=frozenset({'body'}))))

    def leave_group(self, *, group_id: str, group_type: _t.GroupsLeaveGroupBodyGroupType) -> _t.ActionResult:
        """Leave a club or community."""
        return cast('_t.ActionResult', self._runtime.call('groups_leave_group', call_args({'group_id': group_id}, {'body': {'group_type': group_type}}, required=frozenset({'body'}))))

    def respond_to_join_request(self, *, group_id: str, request_id: str, intent: _t.GroupsRespondToJoinRequestBodyIntent, notification_id: str | Unset = UNSET) -> _t.ActionResult:
        """Answer a join request from a notification."""
        return cast('_t.ActionResult', self._runtime.call('groups_respond_to_join_request', call_args({'group_id': group_id, 'request_id': request_id}, {'body': {'intent': intent, 'notification_id': notification_id}}, required=frozenset({'body'}))))

    def invite_to_group(self, *, group_id: str, user_id: str) -> _t.ActionResult:
        """Invite a rider to a club or community."""
        return cast('_t.ActionResult', self._runtime.call('groups_invite_to_group', call_args({'group_id': group_id, 'user_id': user_id})))

    def share_group(self, *, group_id: str, user_id: str) -> _t.ActionResult:
        """Share a club or community with a rider."""
        return cast('_t.ActionResult', self._runtime.call('groups_share_group', call_args({'group_id': group_id, 'user_id': user_id})))

    def transfer_ownership(self, *, group_id: str, new_owner_id: str, redirect_to: str | Unset = UNSET) -> _t.ActionResult:
        """Make another member the owner."""
        return cast('_t.ActionResult', self._runtime.call('groups_transfer_ownership', call_args({'group_id': group_id}, {'body': {'new_owner_id': new_owner_id, 'redirect_to': redirect_to}}, required=frozenset({'body'}))))

    def delete_group(self, *, group_id: str, group_type: _t.GroupsDeleteGroupGroupType) -> _t.ActionResult:
        """Delete a club or community. This cannot be undone."""
        return cast('_t.ActionResult', self._runtime.call('groups_delete_group', call_args({'group_id': group_id, 'group_type': group_type})))

    def report_group(self, *, group_id: str, reason: str) -> _t.ActionResult:
        """Report a club or community to ROUVY."""
        return cast('_t.ActionResult', self._runtime.call('groups_report_group', call_args({'group_id': group_id}, {'body': {'reason': reason}}, required=frozenset({'body'}))))

    def search_members(self, *, group_id: str, query: str, offset: int | Unset = UNSET) -> _t.ActionResult:
        """Find members who can become the owner."""
        return cast('_t.ActionResult', self._runtime.call('groups_search_members', call_args({'group_id': group_id, 'query': query, 'offset': offset})))

class _PostsResource:
    """Operations under ``posts``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def list_comments(self, *, group_id: str, post_id: str, after: str | Unset = UNSET) -> _t.PostsListCommentsResponse:
        """List a post's comments."""
        return cast('_t.PostsListCommentsResponse', self._runtime.call('posts_list_comments', call_args({'group_id': group_id, 'post_id': post_id, 'after': after})))

    def create_comment(self, *, group_id: str, post_id: str, content: str) -> _t.ActionResult:
        """Comment on a post."""
        return cast('_t.ActionResult', self._runtime.call('posts_create_comment', call_args({'group_id': group_id, 'post_id': post_id}, {'body': {'content': content}}, required=frozenset({'body'}))))

    def create_post(self, *, group_id: str, content: str) -> _t.ActionResult:
        """Post a message to a club or community."""
        return cast('_t.ActionResult', self._runtime.call('posts_create_post', call_args({'group_id': group_id}, {'body': {'content': content}}, required=frozenset({'body'}))))

    def delete_post(self, *, group_id: str, post_id: str) -> _t.ActionResult:
        """Delete a post. This cannot be undone."""
        return cast('_t.ActionResult', self._runtime.call('posts_delete_post', call_args({'group_id': group_id, 'post_id': post_id})))

    def delete_comment(self, *, group_id: str, post_id: str, comment_id: str) -> _t.ActionResult:
        """Delete a comment. This cannot be undone."""
        return cast('_t.ActionResult', self._runtime.call('posts_delete_comment', call_args({'group_id': group_id, 'post_id': post_id, 'comment_id': comment_id})))

    def pin_post(self, *, group_id: str, post_id: str) -> _t.ActionResult:
        """Pin a post."""
        return cast('_t.ActionResult', self._runtime.call('posts_pin_post', call_args({'group_id': group_id, 'post_id': post_id})))

    def unpin_post(self, *, group_id: str, post_id: str) -> _t.ActionResult:
        """Unpin a post."""
        return cast('_t.ActionResult', self._runtime.call('posts_unpin_post', call_args({'group_id': group_id, 'post_id': post_id})))

    def report_post(self, *, post_id: str, reason: str) -> _t.ActionResult:
        """Report a post to ROUVY."""
        return cast('_t.ActionResult', self._runtime.call('posts_report_post', call_args({'post_id': post_id}, {'body': {'reason': reason}}, required=frozenset({'body'}))))

    def report_comment(self, *, comment_id: str, reason: str) -> _t.ActionResult:
        """Report a comment to ROUVY."""
        return cast('_t.ActionResult', self._runtime.call('posts_report_comment', call_args({'comment_id': comment_id}, {'body': {'reason': reason}}, required=frozenset({'body'}))))

class _ProfileResource:
    """Operations under ``profile``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def get_overview(self) -> _t.ProfileGetOverviewResponse:
        """Get your profile, career level, friend count, period totals, and recent activities."""
        return cast('_t.ProfileGetOverviewResponse', self._runtime.call('profile_get_overview', call_args({})))

    def get_career(self) -> _t.ProfileGetCareerResponse:
        """Get your career level, experience, and coins."""
        return cast('_t.ProfileGetCareerResponse', self._runtime.call('profile_get_career', call_args({})))

    def get_achievements(self) -> _t.ProfileGetAchievementsResponse:
        """Get your achievements and progress towards them."""
        return cast('_t.ProfileGetAchievementsResponse', self._runtime.call('profile_get_achievements', call_args({})))

    def get_trophies(self) -> _t.ProfileGetTrophiesResponse:
        """Get your trophies from segments and routes."""
        return cast('_t.ProfileGetTrophiesResponse', self._runtime.call('profile_get_trophies', call_args({})))

    def get_social(self) -> _t.ProfileGetSocialResponse:
        """Get your club, communities, and friends."""
        return cast('_t.ProfileGetSocialResponse', self._runtime.call('profile_get_social', call_args({})))

    def get_rider_overview(self, *, id: str) -> _t.ProfileGetRiderOverviewResponse:
        """Get another rider's profile, career level, period totals, and recent activities, as far as their privacy settings allow."""
        return cast('_t.ProfileGetRiderOverviewResponse', self._runtime.call('profile_get_rider_overview', call_args({'id': id})))

    def get_rider_social(self, *, id: str) -> _t.ProfileGetRiderSocialResponse:
        """Get another rider's club, communities, and friends, as far as their privacy settings allow."""
        return cast('_t.ProfileGetRiderSocialResponse', self._runtime.call('profile_get_rider_social', call_args({'id': id})))

    def list_trophies(self, *, page: int | Unset = UNSET) -> _t.ProfileListTrophiesResponse:
        """List trophies, a page at a time."""
        return cast('_t.ProfileListTrophiesResponse', self._runtime.call('profile_list_trophies', call_args({'page': page})))

    def get_year_in_review(self) -> _t.ProfileGetYearInReviewResponse:
        """Get the year-in-review statistics."""
        return cast('_t.ProfileGetYearInReviewResponse', self._runtime.call('profile_get_year_in_review', call_args({})))

class _RewardsResource:
    """Operations under ``rewards``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def get_offer(self, *, campaign_id: str) -> builtins.dict[str, Any]:
        """
        Get a reward offer and its price in coins.

        Mapped from the site's code; its answer has not been observed.
        """
        return cast('builtins.dict[str, Any]', self._runtime.call('rewards_get_offer', call_args({'campaign_id': campaign_id})))

    def redeem_offer(self, *, campaign_id: str, price: float) -> _t.ActionResult:
        """Buy a reward. This spends coins."""
        return cast('_t.ActionResult', self._runtime.call('rewards_redeem_offer', call_args({'campaign_id': campaign_id}, {'body': {'price': price}}, required=frozenset({'body'}))))

class _RoutesResource:
    """Operations under ``routes``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def get_routes_home(self) -> _t.RoutesGetRoutesHomeResponse:
        """Get the routes page: recommended, latest, and featured routes, and collections."""
        return cast('_t.RoutesGetRoutesHomeResponse', self._runtime.call('routes_get_routes_home', call_args({})))

    def search_routes(self, *, search_query: str | Unset = UNSET, min_distance: float | Unset = UNSET, max_distance: float | Unset = UNSET, min_elevation: float | Unset = UNSET, max_elevation: float | Unset = UNSET, min_avg_slope: float | Unset = UNSET, max_avg_slope: float | Unset = UNSET, min_max_slope: float | Unset = UNSET, max_max_slope: float | Unset = UNSET, country: builtins.list[str] | Unset = UNSET, tag: builtins.list[str] | Unset = UNSET, created_by: builtins.list[str] | Unset = UNSET, created_by_self: bool | Unset = UNSET, created_by_friends: bool | Unset = UNSET, include_ridden_routes: bool | Unset = UNSET, include_non_ar_routes: bool | Unset = UNSET, include_community_routes: bool | Unset = UNSET, order_by: _t.RoutesSearchRoutesOrderBy | Unset = UNSET, order_dir: _t.RoutesSearchRoutesOrderDir | Unset = UNSET, offset: int | Unset = UNSET) -> _t.RoutesSearchRoutesResponse:
        """Search routes. Distances and elevations use the account's units."""
        return cast('_t.RoutesSearchRoutesResponse', self._runtime.call('routes_search_routes', call_args({'search_query': search_query, 'min_distance': min_distance, 'max_distance': max_distance, 'min_elevation': min_elevation, 'max_elevation': max_elevation, 'min_avg_slope': min_avg_slope, 'max_avg_slope': max_avg_slope, 'min_max_slope': min_max_slope, 'max_max_slope': max_max_slope, 'country': country, 'tag': tag, 'created_by': created_by, 'created_by_self': created_by_self, 'created_by_friends': created_by_friends, 'include_ridden_routes': include_ridden_routes, 'include_non_ar_routes': include_non_ar_routes, 'include_community_routes': include_community_routes, 'order_by': order_by, 'order_dir': order_dir, 'offset': offset})))

    def get_collection(self, *, slug: str) -> _t.RoutesGetCollectionResponse:
        """Get a route collection, such as `favourite` or `ride-later`."""
        return cast('_t.RoutesGetCollectionResponse', self._runtime.call('routes_get_collection', call_args({'slug': slug})))

    def get_route(self, *, id: str) -> _t.RoutesGetRouteResponse:
        """Get one route with its climbs, segments, and similar routes."""
        return cast('_t.RoutesGetRouteResponse', self._runtime.call('routes_get_route', call_args({'id': id})))

    def get_route_summary(self, *, route_id: str) -> _t.RoutesGetRouteSummaryResponse:
        """Get a route's summary and simplified profile."""
        return cast('_t.RoutesGetRouteSummaryResponse', self._runtime.call('routes_get_route_summary', call_args({'route_id': route_id})))

    def get_route_rider_detail(self, *, route_id: str) -> _t.RoutesGetRouteRiderDetailResponse:
        """Get your own results on a route."""
        return cast('_t.RoutesGetRouteRiderDetailResponse', self._runtime.call('routes_get_route_rider_detail', call_args({'route_id': route_id})))

    def get_leaderboard(self, *, id: str, category: _t.RoutesGetLeaderboardCategory | Unset = UNSET, age_group: _t.RoutesGetLeaderboardAgeGroup | Unset = UNSET, friends_only: bool | Unset = UNSET, page: int | Unset = UNSET) -> _t.RoutesGetLeaderboardResponse:
        """Get a route's leaderboard."""
        return cast('_t.RoutesGetLeaderboardResponse', self._runtime.call('routes_get_leaderboard', call_args({'id': id, 'category': category, 'age_group': age_group, 'friends_only': friends_only, 'page': page})))

    def list_passes(self, *, id: str) -> _t.RoutesListPassesResponse:
        """List the recent rides of a route."""
        return cast('_t.RoutesListPassesResponse', self._runtime.call('routes_list_passes', call_args({'id': id})))

    def list_segments(self, *, id: str) -> _t.RoutesListSegmentsResponse:
        """List a route's segments with their leaderboards."""
        return cast('_t.RoutesListSegmentsResponse', self._runtime.call('routes_list_segments', call_args({'id': id})))

    def get_segment_leaderboard(self, *, segment_id: str, page: int | Unset = UNSET, per_page: int | Unset = UNSET, sex: _t.RoutesGetSegmentLeaderboardSex | Unset = UNSET, age_group: _t.RoutesGetSegmentLeaderboardAgeGroup | Unset = UNSET, friends_only: bool | Unset = UNSET) -> _t.RoutesGetSegmentLeaderboardResponse:
        """Get a segment's 90-day leaderboard."""
        return cast('_t.RoutesGetSegmentLeaderboardResponse', self._runtime.call('routes_get_segment_leaderboard', call_args({'segment_id': segment_id, 'page': page, 'per_page': per_page, 'sex': sex, 'age_group': age_group, 'friends_only': friends_only})))

    def list_segment_passes(self, *, segment_id: str, page: int | Unset = UNSET, per_page: int | Unset = UNSET) -> _t.RoutesListSegmentPassesResponse:
        """List your own times on a segment."""
        return cast('_t.RoutesListSegmentPassesResponse', self._runtime.call('routes_list_segment_passes', call_args({'segment_id': segment_id, 'page': page, 'per_page': per_page})))

    def get_map(self) -> _t.RoutesGetMapResponse:
        """Get the route map: every route's position and the map settings."""
        return cast('_t.RoutesGetMapResponse', self._runtime.call('routes_get_map', call_args({})))

    def get_geometries(self, *, ids: builtins.list[str]) -> _t.RoutesGetGeometriesResponse:
        """Get the map lines of routes."""
        return cast('_t.RoutesGetGeometriesResponse', self._runtime.call('routes_get_geometries', call_args({'ids': ids})))

    def get_route_favorite_state(self, *, collection_slug: str, route_id: str) -> _t.RoutesGetRouteFavoriteStateResponse:
        """Check whether a route is in a collection."""
        return cast('_t.RoutesGetRouteFavoriteStateResponse', self._runtime.call('routes_get_route_favorite_state', call_args({'collection_slug': collection_slug, 'route_id': route_id})))

    def add_to_collection(self, *, collection_slug: str, route_id: str) -> _t.ActionResult:
        """Add a route to a collection, such as `favourite` or `ride-later`."""
        return cast('_t.ActionResult', self._runtime.call('routes_add_to_collection', call_args({'collection_slug': collection_slug, 'route_id': route_id})))

    def remove_from_collection(self, *, collection_slug: str, route_id: str) -> _t.ActionResult:
        """Remove a route from a collection."""
        return cast('_t.ActionResult', self._runtime.call('routes_remove_from_collection', call_args({'collection_slug': collection_slug, 'route_id': route_id})))

    def import_route(self, *, route_file: str | bytes | PathLike[str], route_name: str, elevation_snapping: bool | Unset = UNSET) -> _t.ActionResult:
        """Create a custom route from a GPX or FIT file."""
        return cast('_t.ActionResult', self._runtime.call('routes_import_route', call_args({}, {'body': {'route_file': route_file, 'route_name': route_name, 'elevation_snapping': elevation_snapping}}, required=frozenset({'body'}))))

    def update_map_settings(self, *, user_countries: bool, include_user_completion: bool) -> _t.ActionResult:
        """Change what the route map shows."""
        return cast('_t.ActionResult', self._runtime.call('routes_update_map_settings', call_args({}, {'body': {'user_countries': user_countries, 'include_user_completion': include_user_completion}}, required=frozenset({'body'}))))

class _TrainingPlansResource:
    """Operations under ``training_plans``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def list_training_plans(self) -> _t.TrainingPlansListTrainingPlansResponse:
        """List training plans."""
        return cast('_t.TrainingPlansListTrainingPlansResponse', self._runtime.call('training_plans_list_training_plans', call_args({})))

    def get_training_plan(self, *, id: str) -> _t.TrainingPlansGetTrainingPlanResponse:
        """Get one training plan with its workouts."""
        return cast('_t.TrainingPlansGetTrainingPlanResponse', self._runtime.call('training_plans_get_training_plan', call_args({'id': id})))

    def get_registration(self, *, id: str) -> _t.TrainingPlansGetRegistrationResponse:
        """Check whether you follow a training plan."""
        return cast('_t.TrainingPlansGetRegistrationResponse', self._runtime.call('training_plans_get_registration', call_args({'id': id})))

    def join_training_plan(self, *, id: str, start_at: str) -> _t.ActionResult:
        """Start a training plan. Its workouts are added to the calendar."""
        return cast('_t.ActionResult', self._runtime.call('training_plans_join_training_plan', call_args({'id': id}, {'body': {'start_at': start_at}}, required=frozenset({'body'}))))

    def leave_training_plan(self, *, id: str) -> _t.ActionResult:
        """Leave a training plan."""
        return cast('_t.ActionResult', self._runtime.call('training_plans_leave_training_plan', call_args({'id': id})))

class _WorkoutsResource:
    """Operations under ``workouts``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def get_workouts_home(self) -> _t.WorkoutsGetWorkoutsHomeResponse:
        """Get the workouts page: recommended, latest, and featured workouts, and collections."""
        return cast('_t.WorkoutsGetWorkoutsHomeResponse', self._runtime.call('workouts_get_workouts_home', call_args({})))

    def create_workout(self, *, name: str, access: _t.WorkoutsCreateWorkoutBodyAccess, recommended_route_id: str, segments: builtins.list[_t.WorkoutSegmentInput], description: str | Unset = UNSET, tags: builtins.list[str] | Unset = UNSET, instructions: builtins.list[_t.WorkoutInstruction] | Unset = UNSET) -> _t.ActionResult:
        """Create a workout."""
        return cast('_t.ActionResult', self._runtime.call('workouts_create_workout', call_args({}, {'body': {'name': name, 'description': description, 'tags': tags, 'access': access, 'recommended_route_id': recommended_route_id, 'segments': segments, 'instructions': instructions}}, required=frozenset({'body'}))))

    def search_workouts(self, *, search_query: str | Unset = UNSET, workout_tags: builtins.list[str] | Unset = UNSET, offset: int | Unset = UNSET) -> _t.WorkoutsSearchWorkoutsResponse:
        """Search workouts."""
        return cast('_t.WorkoutsSearchWorkoutsResponse', self._runtime.call('workouts_search_workouts', call_args({'search_query': search_query, 'workout_tags': workout_tags, 'offset': offset})))

    def get_collection(self, *, id: str, order_by: _t.WorkoutsGetCollectionOrderBy | Unset = UNSET, order_dir: _t.WorkoutsGetCollectionOrderDir | Unset = UNSET) -> _t.WorkoutsGetCollectionResponse:
        """Get a workout collection, such as `favourite` or `recommended`."""
        return cast('_t.WorkoutsGetCollectionResponse', self._runtime.call('workouts_get_collection', call_args({'id': id, 'order_by': order_by, 'order_dir': order_dir})))

    def get_workout(self, *, id: str) -> _t.WorkoutsGetWorkoutResponse:
        """Get one workout with its intervals and instructions."""
        return cast('_t.WorkoutsGetWorkoutResponse', self._runtime.call('workouts_get_workout', call_args({'id': id})))

    def update_workout(self, *, id: str, name: str, access: _t.WorkoutsUpdateWorkoutBodyAccess, recommended_route_id: str, segments: builtins.list[_t.WorkoutSegmentInput], description: str | Unset = UNSET, tags: builtins.list[str] | Unset = UNSET, instructions: builtins.list[_t.WorkoutInstruction] | Unset = UNSET) -> _t.ActionResult:
        """Replace a workout you created."""
        return cast('_t.ActionResult', self._runtime.call('workouts_update_workout', call_args({'id': id}, {'body': {'name': name, 'description': description, 'tags': tags, 'access': access, 'recommended_route_id': recommended_route_id, 'segments': segments, 'instructions': instructions}}, required=frozenset({'body'}))))

    def delete_workout(self, *, id: str) -> _t.ActionResult:
        """Delete a workout you created. This cannot be undone."""
        return cast('_t.ActionResult', self._runtime.call('workouts_delete_workout', call_args({'id': id})))

    def get_workout_rider_detail(self, *, workout_id: str) -> _t.WorkoutsGetWorkoutRiderDetailResponse:
        """Get your own state for a workout."""
        return cast('_t.WorkoutsGetWorkoutRiderDetailResponse', self._runtime.call('workouts_get_workout_rider_detail', call_args({'workout_id': workout_id})))

    def get_workout_options(self) -> _t.WorkoutsGetWorkoutOptionsResponse:
        """Get the values the workout editor accepts."""
        return cast('_t.WorkoutsGetWorkoutOptionsResponse', self._runtime.call('workouts_get_workout_options', call_args({})))

    def import_workout(self, *, file: str | bytes | PathLike[str]) -> _t.ActionResult:
        """Create a workout from an ERG, MRC, or ZWO file."""
        return cast('_t.ActionResult', self._runtime.call('workouts_import_workout', call_args({}, {'body': {'file': file}}, required=frozenset({'body'}))))

    def get_workout_favorite_state(self, *, collection_slug: str, workout_id: str) -> _t.WorkoutsGetWorkoutFavoriteStateResponse:
        """Check whether a workout is in a collection."""
        return cast('_t.WorkoutsGetWorkoutFavoriteStateResponse', self._runtime.call('workouts_get_workout_favorite_state', call_args({'collection_slug': collection_slug, 'workout_id': workout_id})))

    def add_to_collection(self, *, collection_slug: str, workout_id: str) -> _t.ActionResult:
        """Add a workout to a collection, such as `favourite`."""
        return cast('_t.ActionResult', self._runtime.call('workouts_add_to_collection', call_args({'collection_slug': collection_slug, 'workout_id': workout_id})))

    def remove_from_collection(self, *, collection_slug: str, workout_id: str) -> _t.ActionResult:
        """Remove a workout from a collection."""
        return cast('_t.ActionResult', self._runtime.call('workouts_remove_from_collection', call_args({'collection_slug': collection_slug, 'workout_id': workout_id})))


class Client:
    """
    ROUVY client.

    Default base URL: https://riders.rouvy.com
    """

    def __init__(
        self,
        *,
        base_url: str | None = None,
        auth: AuthProvider | None = None,
        transport: Transport | None = None,
        middleware: Sequence[Middleware] | None = None,
        validate: bool = True,
        timeout: float = 30.0,
        allow_private: bool = False,
        response_validation: str = "strict",
        proxy: str | None = None,
        protocols: Mapping[str, Any] | None = None,
        hooks: Sequence[Any] = (),
    ) -> None:
        self._runtime = RuntimeClient(
            _model(),
            base_url=base_url,
            auth=auth,
            transport=transport,
            middleware=middleware,
            validate=validate,
            timeout=timeout,
            allow_private=allow_private,
            response_validation=response_validation,
            proxy=proxy,
            protocols={**PROTOCOLS, **(protocols or {})},
            hooks=hooks,
        )
        self.account = _AccountResource(self._runtime)
        self.activities = _ActivitiesResource(self._runtime)
        self.assistant = _AssistantResource(self._runtime)
        self.calendar = _CalendarResource(self._runtime)
        self.challenges = _ChallengesResource(self._runtime)
        self.community = _CommunityResource(self._runtime)
        self.events = _EventsResource(self._runtime)
        self.friends = _FriendsResource(self._runtime)
        self.groups = _GroupsResource(self._runtime)
        self.posts = _PostsResource(self._runtime)
        self.profile = _ProfileResource(self._runtime)
        self.rewards = _RewardsResource(self._runtime)
        self.routes = _RoutesResource(self._runtime)
        self.training_plans = _TrainingPlansResource(self._runtime)
        self.workouts = _WorkoutsResource(self._runtime)
