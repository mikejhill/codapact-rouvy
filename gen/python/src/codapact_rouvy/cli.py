"""Command line interface generated from the command model. Do not edit."""

# ruff: noqa: E501
from __future__ import annotations

import argparse
from collections.abc import Sequence
from typing import Any

from codapact.runtime.cli import (
    CliRuntime,
    binary_value,
    compact,
    integer,
    json_present,
    number,
)

from .client import Client
from .client import PROTOCOLS as _protocols
from .client import _model as _api_model

RUNTIME = CliRuntime(program='codapact-rouvy', env_prefix='ROUVY', version='0.1.0', distribution='codapact-rouvy', api_name='ROUVY', api_version='2026-12-19', model=_api_model, auth_plugin='codapact_rouvy._account:provider', auth_config={'account': {'check': 'account_get_settings', 'docs': "The email and password of your ROUVY account. ROUVY's firewall must let this program sign in; see the README's section on the firewall.", 'fields': {'email': {'help': 'account email'}, 'password': {'secret': True, 'help': 'account password'}}}}, protocols=_protocols, skill='codapact_rouvy')
RAW = argparse.RawDescriptionHelpFormatter



def _run_account_get_account(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.account.get_account(**kwargs)


def _run_account_get_settings(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.account.get_settings(**kwargs)


def _run_account_update_profile(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'current_username': args.p_current_username, 'username': args.p_username, 'first_name': args.p_first_name, 'last_name': args.p_last_name, 'country_iso_code': args.p_country_iso_code, 'gender': args.p_gender, 'date_of_birth': args.p_date_of_birth, 'timezone': args.p_timezone, 'language': args.p_language})
    return client.account.update_profile(**kwargs)


def _run_account_update_body_metrics(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'weight': args.p_weight, 'height': args.p_height, 'units': args.p_units})
    return client.account.update_body_metrics(**kwargs)


def _run_account_update_privacy(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'privacy': args.p_privacy})
    return client.account.update_privacy(**kwargs)


def _run_account_upload_avatar(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'avatar': args.p_avatar})
    return client.account.upload_avatar(**kwargs)


def _run_account_get_zones(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.account.get_zones(**kwargs)


def _run_account_update_zones(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'type_': args.p_type, 'zones': args.p_zones, 'old_value': args.p_old_value, 'value': args.p_value, 'ftp_source': args.p_ftp_source})
    return client.account.update_zones(**kwargs)


def _run_account_list_connected_apps(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.account.list_connected_apps(**kwargs)


def _run_account_connect_app(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_provider_id', 'PROVIDER_ID (or --provider-id)')
    kwargs = compact({'provider_id': getattr(args, 'p_provider_id', None), 'redirect_url': args.p_redirect_url})
    return client.account.connect_app(**kwargs)


def _run_account_disconnect_app(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_provider_id', 'PROVIDER_ID (or --provider-id)')
    kwargs = compact({'provider_id': getattr(args, 'p_provider_id', None), 'redirect_url': args.p_redirect_url})
    RUNTIME.confirm(args, 'account disconnect-app')
    return client.account.disconnect_app(**kwargs)


def _run_account_set_app_sync(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_provider_id', 'PROVIDER_ID (or --provider-id)')
    kwargs = compact({'provider_id': getattr(args, 'p_provider_id', None), 'sync': args.p_sync})
    return client.account.set_app_sync(**kwargs)


def _run_account_set_app_description(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_provider_id', 'PROVIDER_ID (or --provider-id)')
    kwargs = compact({'provider_id': getattr(args, 'p_provider_id', None), 'generate_description': args.p_generate_description})
    return client.account.set_app_description(**kwargs)


def _run_account_revoke_external_app(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_grant_id', 'GRANT_ID (or --grant-id)')
    kwargs = compact({'grant_id': getattr(args, 'p_grant_id', None)})
    RUNTIME.confirm(args, 'account revoke-external-app')
    return client.account.revoke_external_app(**kwargs)


def _run_account_list_connected_devices(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.account.list_connected_devices(**kwargs)


def _run_account_remove_device(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_device_id', 'DEVICE_ID (or --device-id)')
    kwargs = compact({'device_id': getattr(args, 'p_device_id', None)})
    RUNTIME.confirm(args, 'account remove-device')
    return client.account.remove_device(**kwargs)


def _run_account_get_notification_settings(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.account.get_notification_settings(**kwargs)


def _run_account_mark_notifications_seen(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'notification_ids': args.p_notification_ids})
    return client.account.mark_notifications_seen(**kwargs)


def _run_account_mute_user(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_muted_uid', 'MUTED_UID (or --muted-uid)')
    kwargs = compact({'muted_uid': getattr(args, 'p_muted_uid', None)})
    return client.account.mute_user(**kwargs)


def _run_account_unmute_user(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_muted_uid', 'MUTED_UID (or --muted-uid)')
    kwargs = compact({'muted_uid': getattr(args, 'p_muted_uid', None)})
    RUNTIME.confirm(args, 'account unmute-user')
    return client.account.unmute_user(**kwargs)


def _run_account_import_career_data(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'units': args.p_units, 'total_distance': args.p_total_distance, 'total_elevation': args.p_total_elevation, 'screenshot': args.p_screenshot})
    return client.account.import_career_data(**kwargs)


def _run_activities_get_feed(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.activities.get_feed(**kwargs)


def _run_activities_list_feed_activities(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'activities': args.p_activities, 'offset': args.p_offset})
    return client.activities.list_feed_activities(**kwargs)


def _run_activities_list_activities(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'offset': args.p_offset, 'title_search': args.p_title_search, 'firebase_uid': args.p_firebase_uid})
    return client.activities.list_activities(**kwargs)


def _run_activities_list_outdoor_activities(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'offset': args.p_offset, 'firebase_uid': args.p_firebase_uid})
    return client.activities.list_outdoor_activities(**kwargs)


def _run_activities_get_activity(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.activities.get_activity(**kwargs)


def _run_activities_get_month_stats(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'year': args.p_year, 'month': args.p_month})
    return client.activities.get_month_stats(**kwargs)


def _run_activities_delete_activity(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_activity_id', 'ACTIVITY_ID (or --activity-id)')
    kwargs = compact({'activity_id': getattr(args, 'p_activity_id', None)})
    RUNTIME.confirm(args, 'activities delete-activity')
    return client.activities.delete_activity(**kwargs)


def _run_activities_share_activity(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_activity_id', 'ACTIVITY_ID (or --activity-id)')
    kwargs = compact({'activity_id': getattr(args, 'p_activity_id', None), 'provider_id': args.p_provider_id})
    return client.activities.share_activity(**kwargs)


def _run_activities_download_images(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'filename': args.p_filename})
    return client.activities.download_images(**kwargs)


def _run_assistant_ask_assistant(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'message': args.p_message})
    return client.assistant.ask_assistant(**kwargs)


def _run_assistant_clear_assistant(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    RUNTIME.confirm(args, 'assistant clear-assistant')
    return client.assistant.clear_assistant(**kwargs)


def _run_calendar_get_calendar(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'year': args.p_year, 'month': args.p_month, 'week': args.p_week})
    return client.calendar.get_calendar(**kwargs)


def _run_calendar_list_scheduled_entries(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'current_year': args.p_current_year, 'current_month': args.p_current_month})
    return client.calendar.list_scheduled_entries(**kwargs)


def _run_calendar_create_entry(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'entity_type': args.p_entity_type, 'entity_id': args.p_entity_id, 'schedule_at': args.p_schedule_at})
    return client.calendar.create_entry(**kwargs)


def _run_calendar_search_items(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'search_query': args.p_search_query, 'search_type': args.p_search_type})
    return client.calendar.search_items(**kwargs)


def _run_calendar_reschedule_entry(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_calendar_entry_uid', 'CALENDAR_ENTRY_UID (or --calendar-entry-uid)')
    kwargs = compact({'calendar_entry_uid': getattr(args, 'p_calendar_entry_uid', None), 'new_schedule_at': args.p_new_schedule_at, 'current_schedule_at': args.p_current_schedule_at, 'time_offset_ms': args.p_time_offset_ms})
    return client.calendar.reschedule_entry(**kwargs)


def _run_calendar_delete_entry(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_calendar_entry_uid', 'CALENDAR_ENTRY_UID (or --calendar-entry-uid)')
    kwargs = compact({'calendar_entry_uid': getattr(args, 'p_calendar_entry_uid', None)})
    RUNTIME.confirm(args, 'calendar delete-entry')
    return client.calendar.delete_entry(**kwargs)


def _run_challenges_get_challenges_home(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.challenges.get_challenges_home(**kwargs)


def _run_challenges_list_challenges(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_status', 'STATUS (or --status)')
    kwargs = compact({'status': getattr(args, 'p_status', None)})
    return client.challenges.list_challenges(**kwargs)


def _run_challenges_get_challenge(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.challenges.get_challenge(**kwargs)


def _run_challenges_get_results(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'category': args.p_category, 'age_group': args.p_age_group, 'friends_only': args.p_friends_only, 'page': args.p_page})
    return client.challenges.get_results(**kwargs)


def _run_challenges_join_challenge(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.challenges.join_challenge(**kwargs)


def _run_challenges_leave_challenge(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    RUNTIME.confirm(args, 'challenges leave-challenge')
    return client.challenges.leave_challenge(**kwargs)


def _run_challenges_get_long_term_challenge(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_slug', 'SLUG (or --slug)')
    kwargs = compact({'slug': getattr(args, 'p_slug', None)})
    return client.challenges.get_long_term_challenge(**kwargs)


def _run_challenges_join_long_term_challenge(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_slug', 'SLUG (or --slug)')
    kwargs = compact({'slug': getattr(args, 'p_slug', None)})
    return client.challenges.join_long_term_challenge(**kwargs)


def _run_challenges_get_community_challenge(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.challenges.get_community_challenge(**kwargs)


def _run_challenges_list_community_contributors(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'category': args.p_category, 'age_group': args.p_age_group, 'friends_only': args.p_friends_only, 'page': args.p_page})
    return client.challenges.list_community_contributors(**kwargs)


def _run_challenges_join_community_challenge(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.challenges.join_community_challenge(**kwargs)


def _run_challenges_get_club_challenge(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.challenges.get_club_challenge(**kwargs)


def _run_challenges_list_club_challenge_members(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.challenges.list_club_challenge_members(**kwargs)


def _run_challenges_pick_club_challenge_route(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    RUNTIME.require(args, 'p_route_id', 'ROUTE_ID (or --route-id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'route_id': getattr(args, 'p_route_id', None)})
    return client.challenges.pick_club_challenge_route(**kwargs)


def _run_challenges_release_club_challenge_route(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    RUNTIME.require(args, 'p_route_id', 'ROUTE_ID (or --route-id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'route_id': getattr(args, 'p_route_id', None)})
    RUNTIME.confirm(args, 'challenges release-club-challenge-route')
    return client.challenges.release_club_challenge_route(**kwargs)


def _run_challenges_finish_club_challenge_picks(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.challenges.finish_club_challenge_picks(**kwargs)


def _run_challenges_poke_club_member(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    RUNTIME.require(args, 'p_target_uid', 'TARGET_UID (or --target-uid)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'target_uid': getattr(args, 'p_target_uid', None)})
    return client.challenges.poke_club_member(**kwargs)


def _run_community_get_voting(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.community.get_voting(**kwargs)


def _run_community_vote(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_poll_id', 'POLL_ID (or --poll-id)')
    kwargs = compact({'poll_id': getattr(args, 'p_poll_id', None), 'option_id': args.p_option_id})
    return client.community.vote(**kwargs)


def _run_community_hide_poll(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_poll_id', 'POLL_ID (or --poll-id)')
    kwargs = compact({'poll_id': getattr(args, 'p_poll_id', None)})
    return client.community.hide_poll(**kwargs)


def _run_community_get_explore(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.community.get_explore(**kwargs)


def _run_community_get_content_previews(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'refs': args.p_refs})
    return client.community.get_content_previews(**kwargs)


def _run_events_get_events_home(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.events.get_events_home(**kwargs)


def _run_events_create_event(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'route_id': args.p_route_id, 'title': args.p_title, 'type_': args.p_type, 'accessibility': args.p_accessibility, 'date_time_local': args.p_date_time_local, 'date_time_offset': args.p_date_time_offset, 'laps_count': args.p_laps_count, 'is_multilap': args.p_is_multilap, 'disable_drafting': args.p_disable_drafting, 'smart_trainers_only': args.p_smart_trainers_only})
    return client.events.create_event(**kwargs)


def _run_events_search_events(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'search_query': args.p_search_query, 'non_drafting': args.p_non_drafting, 'official': args.p_official, 'smart_trainers_only': args.p_smart_trainers_only, 'joined': args.p_joined, 'date_range': args.p_date_range, 'date_from': args.p_date_from, 'time_from': args.p_time_from, 'date_to': args.p_date_to, 'time_to': args.p_time_to, 'created_by_friends_of': args.p_created_by_friends_of, 'created_by_self': args.p_created_by_self, 'created_by': args.p_created_by, 'offset': args.p_offset})
    return client.events.search_events(**kwargs)


def _run_events_get_event(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_event_id', 'EVENT_ID (or --event-id)')
    kwargs = compact({'event_id': getattr(args, 'p_event_id', None)})
    return client.events.get_event(**kwargs)


def _run_events_get_leaderboard(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_event_id', 'EVENT_ID (or --event-id)')
    kwargs = compact({'event_id': getattr(args, 'p_event_id', None), 'category': args.p_category, 'age_group': args.p_age_group, 'friends_only': args.p_friends_only, 'page': args.p_page})
    return client.events.get_leaderboard(**kwargs)


def _run_events_list_registrations(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_event_id', 'EVENT_ID (or --event-id)')
    kwargs = compact({'event_id': getattr(args, 'p_event_id', None)})
    return client.events.list_registrations(**kwargs)


def _run_events_get_event_rider_detail(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_event_session_id', 'EVENT_SESSION_ID (or --event-session-id)')
    kwargs = compact({'event_session_id': getattr(args, 'p_event_session_id', None)})
    return client.events.get_event_rider_detail(**kwargs)


def _run_events_join_event(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_event_id', 'EVENT_ID (or --event-id)')
    kwargs = compact({'event_id': getattr(args, 'p_event_id', None)})
    return client.events.join_event(**kwargs)


def _run_events_leave_event(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_event_id', 'EVENT_ID (or --event-id)')
    kwargs = compact({'event_id': getattr(args, 'p_event_id', None)})
    RUNTIME.confirm(args, 'events leave-event')
    return client.events.leave_event(**kwargs)


def _run_events_set_leader(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_event_id', 'EVENT_ID (or --event-id)')
    kwargs = compact({'event_id': getattr(args, 'p_event_id', None), 'firebase_uid': args.p_firebase_uid})
    return client.events.set_leader(**kwargs)


def _run_events_get_event_options(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'route_id': args.p_route_id})
    return client.events.get_event_options(**kwargs)


def _run_events_update_event(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_session_id', 'SESSION_ID (or --session-id)')
    kwargs = compact({'session_id': getattr(args, 'p_session_id', None), 'route_id': args.p_route_id, 'title': args.p_title, 'type_': args.p_type, 'accessibility': args.p_accessibility, 'date_time_local': args.p_date_time_local, 'date_time_offset': args.p_date_time_offset, 'laps_count': args.p_laps_count, 'is_multilap': args.p_is_multilap, 'disable_drafting': args.p_disable_drafting, 'smart_trainers_only': args.p_smart_trainers_only})
    return client.events.update_event(**kwargs)


def _run_events_delete_event(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_session_id', 'SESSION_ID (or --session-id)')
    kwargs = compact({'session_id': getattr(args, 'p_session_id', None)})
    RUNTIME.confirm(args, 'events delete-event')
    return client.events.delete_event(**kwargs)


def _run_events_invite_rider(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_session_id', 'SESSION_ID (or --session-id)')
    kwargs = compact({'session_id': getattr(args, 'p_session_id', None), 'uid': args.p_uid})
    return client.events.invite_rider(**kwargs)


def _run_events_invite_all_friends(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_session_id', 'SESSION_ID (or --session-id)')
    kwargs = compact({'session_id': getattr(args, 'p_session_id', None)})
    return client.events.invite_all_friends(**kwargs)


def _run_events_share_with_club(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_session_id', 'SESSION_ID (or --session-id)')
    kwargs = compact({'session_id': getattr(args, 'p_session_id', None), 'invite_members': args.p_invite_members, 'post_to_feed': args.p_post_to_feed})
    return client.events.share_with_club(**kwargs)


def _run_events_accept_invitation(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_invitation_id', 'INVITATION_ID (or --invitation-id)')
    kwargs = compact({'invitation_id': getattr(args, 'p_invitation_id', None), 'session_id': args.p_session_id})
    return client.events.accept_invitation(**kwargs)


def _run_events_decline_invitation(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_invitation_id', 'INVITATION_ID (or --invitation-id)')
    kwargs = compact({'invitation_id': getattr(args, 'p_invitation_id', None)})
    return client.events.decline_invitation(**kwargs)


def _run_events_download_activities(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.events.download_activities(**kwargs)


def _run_friends_get_friends(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.friends.get_friends(**kwargs)


def _run_friends_list_friends(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'offset': args.p_offset})
    return client.friends.list_friends(**kwargs)


def _run_friends_search_users(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'query': args.p_query, 'offset': args.p_offset})
    return client.friends.search_users(**kwargs)


def _run_friends_send_request(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_friend_id', 'FRIEND_ID (or --friend-id)')
    kwargs = compact({'friend_id': getattr(args, 'p_friend_id', None), 'username': args.p_username})
    return client.friends.send_request(**kwargs)


def _run_friends_accept_request(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_request_id', 'REQUEST_ID (or --request-id)')
    kwargs = compact({'request_id': getattr(args, 'p_request_id', None), 'friend_id': args.p_friend_id})
    return client.friends.accept_request(**kwargs)


def _run_friends_decline_request(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_request_id', 'REQUEST_ID (or --request-id)')
    kwargs = compact({'request_id': getattr(args, 'p_request_id', None)})
    return client.friends.decline_request(**kwargs)


def _run_friends_remove_friend(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_friend_id', 'FRIEND_ID (or --friend-id)')
    kwargs = compact({'friend_id': getattr(args, 'p_friend_id', None)})
    RUNTIME.confirm(args, 'friends remove-friend')
    return client.friends.remove_friend(**kwargs)


def _run_groups_get_social_home(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.groups.get_social_home(**kwargs)


def _run_groups_search_clubs(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'search': args.p_search, 'offset': args.p_offset})
    return client.groups.search_clubs(**kwargs)


def _run_groups_get_club(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.groups.get_club(**kwargs)


def _run_groups_update_club(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'name': args.p_name, 'tag': args.p_tag, 'description': args.p_description, 'access': args.p_access, 'country': args.p_country, 'recruiting': args.p_recruiting, 'focus': args.p_focus, 'wkg': args.p_wkg, 'riding_time': args.p_riding_time})
    return client.groups.update_club(**kwargs)


def _run_groups_list_club_members(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.groups.list_club_members(**kwargs)


def _run_groups_set_club_member_role(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    RUNTIME.require(args, 'p_user_id', 'USER_ID (or --user-id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'user_id': getattr(args, 'p_user_id', None), 'role': args.p_role})
    return client.groups.set_club_member_role(**kwargs)


def _run_groups_remove_club_member(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    RUNTIME.require(args, 'p_user_id', 'USER_ID (or --user-id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'user_id': getattr(args, 'p_user_id', None)})
    RUNTIME.confirm(args, 'groups remove-club-member')
    return client.groups.remove_club_member(**kwargs)


def _run_groups_block_club_member(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    RUNTIME.require(args, 'p_user_id', 'USER_ID (or --user-id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'user_id': getattr(args, 'p_user_id', None)})
    return client.groups.block_club_member(**kwargs)


def _run_groups_unblock_club_member(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    RUNTIME.require(args, 'p_user_id', 'USER_ID (or --user-id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'user_id': getattr(args, 'p_user_id', None)})
    RUNTIME.confirm(args, 'groups unblock-club-member')
    return client.groups.unblock_club_member(**kwargs)


def _run_groups_accept_club_request(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    RUNTIME.require(args, 'p_request_id', 'REQUEST_ID (or --request-id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'request_id': getattr(args, 'p_request_id', None)})
    return client.groups.accept_club_request(**kwargs)


def _run_groups_decline_club_request(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    RUNTIME.require(args, 'p_request_id', 'REQUEST_ID (or --request-id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'request_id': getattr(args, 'p_request_id', None)})
    return client.groups.decline_club_request(**kwargs)


def _run_groups_search_communities(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'search': args.p_search, 'offset': args.p_offset})
    return client.groups.search_communities(**kwargs)


def _run_groups_get_community(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.groups.get_community(**kwargs)


def _run_groups_update_community(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'name': args.p_name, 'description': args.p_description, 'feed_settings': args.p_feed_settings})
    return client.groups.update_community(**kwargs)


def _run_groups_list_community_members(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.groups.list_community_members(**kwargs)


def _run_groups_set_community_member_role(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    RUNTIME.require(args, 'p_user_id', 'USER_ID (or --user-id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'user_id': getattr(args, 'p_user_id', None), 'role': args.p_role})
    return client.groups.set_community_member_role(**kwargs)


def _run_groups_remove_community_member(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    RUNTIME.require(args, 'p_user_id', 'USER_ID (or --user-id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'user_id': getattr(args, 'p_user_id', None)})
    RUNTIME.confirm(args, 'groups remove-community-member')
    return client.groups.remove_community_member(**kwargs)


def _run_groups_block_community_member(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    RUNTIME.require(args, 'p_user_id', 'USER_ID (or --user-id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'user_id': getattr(args, 'p_user_id', None)})
    return client.groups.block_community_member(**kwargs)


def _run_groups_unblock_community_member(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    RUNTIME.require(args, 'p_user_id', 'USER_ID (or --user-id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'user_id': getattr(args, 'p_user_id', None)})
    RUNTIME.confirm(args, 'groups unblock-community-member')
    return client.groups.unblock_community_member(**kwargs)


def _run_groups_accept_community_request(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    RUNTIME.require(args, 'p_request_id', 'REQUEST_ID (or --request-id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'request_id': getattr(args, 'p_request_id', None)})
    return client.groups.accept_community_request(**kwargs)


def _run_groups_decline_community_request(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    RUNTIME.require(args, 'p_request_id', 'REQUEST_ID (or --request-id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'request_id': getattr(args, 'p_request_id', None)})
    return client.groups.decline_community_request(**kwargs)


def _run_groups_get_club_leaderboard(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.groups.get_club_leaderboard(**kwargs)


def _run_groups_set_club_logo(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'image': args.p_image})
    return client.groups.set_club_logo(**kwargs)


def _run_groups_remove_club_logo(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    RUNTIME.confirm(args, 'groups remove-club-logo')
    return client.groups.remove_club_logo(**kwargs)


def _run_groups_set_community_logo(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'logo': args.p_logo})
    return client.groups.set_community_logo(**kwargs)


def _run_groups_remove_community_logo(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    RUNTIME.confirm(args, 'groups remove-community-logo')
    return client.groups.remove_community_logo(**kwargs)


def _run_groups_set_community_cover(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'cover_image': args.p_cover_image})
    return client.groups.set_community_cover(**kwargs)


def _run_groups_remove_community_cover(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    RUNTIME.confirm(args, 'groups remove-community-cover')
    return client.groups.remove_community_cover(**kwargs)


def _run_groups_get_club_draft(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.groups.get_club_draft(**kwargs)


def _run_groups_save_club_draft(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'name': args.p_name, 'tag': args.p_tag, 'description': args.p_description, 'access': args.p_access, 'country': args.p_country, 'recruiting': args.p_recruiting, 'focus': args.p_focus, 'wkg': args.p_wkg, 'riding_time': args.p_riding_time})
    return client.groups.save_club_draft(**kwargs)


def _run_groups_create_club(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'force': args.p_force})
    return client.groups.create_club(**kwargs)


def _run_groups_get_community_draft(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.groups.get_community_draft(**kwargs)


def _run_groups_save_community_draft(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'name': args.p_name, 'description': args.p_description, 'feed_settings': args.p_feed_settings})
    return client.groups.save_community_draft(**kwargs)


def _run_groups_create_community(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.groups.create_community(**kwargs)


def _run_groups_get_membership_conflict(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.groups.get_membership_conflict(**kwargs)


def _run_groups_join_group(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'group_type': args.p_group_type, 'force_join': args.p_force_join})
    return client.groups.join_group(**kwargs)


def _run_groups_request_membership(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'group_type': args.p_group_type, 'force_join': args.p_force_join})
    return client.groups.request_membership(**kwargs)


def _run_groups_cancel_membership_request(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'group_type': args.p_group_type, 'request_id': args.p_request_id})
    return client.groups.cancel_membership_request(**kwargs)


def _run_groups_accept_group_invitation(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'group_type': args.p_group_type, 'request_id': args.p_request_id, 'force_join': args.p_force_join})
    return client.groups.accept_group_invitation(**kwargs)


def _run_groups_decline_group_invitation(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'group_type': args.p_group_type, 'request_id': args.p_request_id})
    return client.groups.decline_group_invitation(**kwargs)


def _run_groups_leave_group(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'group_type': args.p_group_type})
    return client.groups.leave_group(**kwargs)


def _run_groups_respond_to_join_request(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    RUNTIME.require(args, 'p_request_id', 'REQUEST_ID (or --request-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'request_id': getattr(args, 'p_request_id', None), 'intent': args.p_intent, 'notification_id': args.p_notification_id})
    return client.groups.respond_to_join_request(**kwargs)


def _run_groups_invite_to_group(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    RUNTIME.require(args, 'p_user_id', 'USER_ID (or --user-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'user_id': getattr(args, 'p_user_id', None)})
    return client.groups.invite_to_group(**kwargs)


def _run_groups_share_group(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    RUNTIME.require(args, 'p_user_id', 'USER_ID (or --user-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'user_id': getattr(args, 'p_user_id', None)})
    return client.groups.share_group(**kwargs)


def _run_groups_transfer_ownership(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'new_owner_id': args.p_new_owner_id, 'redirect_to': args.p_redirect_to})
    return client.groups.transfer_ownership(**kwargs)


def _run_groups_delete_group(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'group_type': args.p_group_type})
    RUNTIME.confirm(args, 'groups delete-group')
    return client.groups.delete_group(**kwargs)


def _run_groups_report_group(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'reason': args.p_reason})
    return client.groups.report_group(**kwargs)


def _run_groups_search_members(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'query': args.p_query, 'offset': args.p_offset})
    return client.groups.search_members(**kwargs)


def _run_posts_list_comments(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    RUNTIME.require(args, 'p_post_id', 'POST_ID (or --post-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'post_id': getattr(args, 'p_post_id', None), 'after': args.p_after})
    return client.posts.list_comments(**kwargs)


def _run_posts_create_comment(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    RUNTIME.require(args, 'p_post_id', 'POST_ID (or --post-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'post_id': getattr(args, 'p_post_id', None), 'content': args.p_content})
    return client.posts.create_comment(**kwargs)


def _run_posts_create_post(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'content': args.p_content})
    return client.posts.create_post(**kwargs)


def _run_posts_delete_post(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    RUNTIME.require(args, 'p_post_id', 'POST_ID (or --post-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'post_id': getattr(args, 'p_post_id', None)})
    RUNTIME.confirm(args, 'posts delete-post')
    return client.posts.delete_post(**kwargs)


def _run_posts_delete_comment(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    RUNTIME.require(args, 'p_post_id', 'POST_ID (or --post-id)')
    RUNTIME.require(args, 'p_comment_id', 'COMMENT_ID (or --comment-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'post_id': getattr(args, 'p_post_id', None), 'comment_id': getattr(args, 'p_comment_id', None)})
    RUNTIME.confirm(args, 'posts delete-comment')
    return client.posts.delete_comment(**kwargs)


def _run_posts_pin_post(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    RUNTIME.require(args, 'p_post_id', 'POST_ID (or --post-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'post_id': getattr(args, 'p_post_id', None)})
    return client.posts.pin_post(**kwargs)


def _run_posts_unpin_post(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_group_id', 'GROUP_ID (or --group-id)')
    RUNTIME.require(args, 'p_post_id', 'POST_ID (or --post-id)')
    kwargs = compact({'group_id': getattr(args, 'p_group_id', None), 'post_id': getattr(args, 'p_post_id', None)})
    RUNTIME.confirm(args, 'posts unpin-post')
    return client.posts.unpin_post(**kwargs)


def _run_posts_report_post(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_post_id', 'POST_ID (or --post-id)')
    kwargs = compact({'post_id': getattr(args, 'p_post_id', None), 'reason': args.p_reason})
    return client.posts.report_post(**kwargs)


def _run_posts_report_comment(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_comment_id', 'COMMENT_ID (or --comment-id)')
    kwargs = compact({'comment_id': getattr(args, 'p_comment_id', None), 'reason': args.p_reason})
    return client.posts.report_comment(**kwargs)


def _run_profile_get_overview(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.profile.get_overview(**kwargs)


def _run_profile_get_career(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.profile.get_career(**kwargs)


def _run_profile_get_achievements(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.profile.get_achievements(**kwargs)


def _run_profile_get_trophies(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.profile.get_trophies(**kwargs)


def _run_profile_get_social(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.profile.get_social(**kwargs)


def _run_profile_get_rider_overview(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.profile.get_rider_overview(**kwargs)


def _run_profile_get_rider_social(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.profile.get_rider_social(**kwargs)


def _run_profile_list_trophies(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'page': args.p_page})
    return client.profile.list_trophies(**kwargs)


def _run_profile_get_year_in_review(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.profile.get_year_in_review(**kwargs)


def _run_rewards_get_offer(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_campaign_id', 'CAMPAIGN_ID (or --campaign-id)')
    kwargs = compact({'campaign_id': getattr(args, 'p_campaign_id', None)})
    return client.rewards.get_offer(**kwargs)


def _run_rewards_redeem_offer(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_campaign_id', 'CAMPAIGN_ID (or --campaign-id)')
    kwargs = compact({'campaign_id': getattr(args, 'p_campaign_id', None), 'price': args.p_price})
    return client.rewards.redeem_offer(**kwargs)


def _run_routes_get_routes_home(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.routes.get_routes_home(**kwargs)


def _run_routes_search_routes(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'search_query': args.p_search_query, 'min_distance': args.p_min_distance, 'max_distance': args.p_max_distance, 'min_elevation': args.p_min_elevation, 'max_elevation': args.p_max_elevation, 'min_avg_slope': args.p_min_avg_slope, 'max_avg_slope': args.p_max_avg_slope, 'min_max_slope': args.p_min_max_slope, 'max_max_slope': args.p_max_max_slope, 'country': args.p_country, 'tag': args.p_tag, 'created_by': args.p_created_by, 'created_by_self': args.p_created_by_self, 'created_by_friends': args.p_created_by_friends, 'include_ridden_routes': args.p_include_ridden_routes, 'include_non_ar_routes': args.p_include_non_ar_routes, 'include_community_routes': args.p_include_community_routes, 'order_by': args.p_order_by, 'order_dir': args.p_order_dir, 'offset': args.p_offset})
    return client.routes.search_routes(**kwargs)


def _run_routes_get_collection(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_slug', 'SLUG (or --slug)')
    kwargs = compact({'slug': getattr(args, 'p_slug', None)})
    return client.routes.get_collection(**kwargs)


def _run_routes_get_route(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.routes.get_route(**kwargs)


def _run_routes_get_route_summary(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_route_id', 'ROUTE_ID (or --route-id)')
    kwargs = compact({'route_id': getattr(args, 'p_route_id', None)})
    return client.routes.get_route_summary(**kwargs)


def _run_routes_get_route_rider_detail(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_route_id', 'ROUTE_ID (or --route-id)')
    kwargs = compact({'route_id': getattr(args, 'p_route_id', None)})
    return client.routes.get_route_rider_detail(**kwargs)


def _run_routes_get_leaderboard(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'category': args.p_category, 'age_group': args.p_age_group, 'friends_only': args.p_friends_only, 'page': args.p_page})
    return client.routes.get_leaderboard(**kwargs)


def _run_routes_list_passes(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.routes.list_passes(**kwargs)


def _run_routes_list_segments(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.routes.list_segments(**kwargs)


def _run_routes_get_segment_leaderboard(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_segment_id', 'SEGMENT_ID (or --segment-id)')
    kwargs = compact({'segment_id': getattr(args, 'p_segment_id', None), 'page': args.p_page, 'per_page': args.p_per_page, 'sex': args.p_sex, 'age_group': args.p_age_group, 'friends_only': args.p_friends_only})
    return client.routes.get_segment_leaderboard(**kwargs)


def _run_routes_list_segment_passes(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_segment_id', 'SEGMENT_ID (or --segment-id)')
    kwargs = compact({'segment_id': getattr(args, 'p_segment_id', None), 'page': args.p_page, 'per_page': args.p_per_page})
    return client.routes.list_segment_passes(**kwargs)


def _run_routes_get_map(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.routes.get_map(**kwargs)


def _run_routes_get_geometries(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'ids': args.p_ids})
    return client.routes.get_geometries(**kwargs)


def _run_routes_get_route_favorite_state(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_collection_slug', 'COLLECTION_SLUG (or --collection-slug)')
    RUNTIME.require(args, 'p_route_id', 'ROUTE_ID (or --route-id)')
    kwargs = compact({'collection_slug': getattr(args, 'p_collection_slug', None), 'route_id': getattr(args, 'p_route_id', None)})
    return client.routes.get_route_favorite_state(**kwargs)


def _run_routes_add_to_collection(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_collection_slug', 'COLLECTION_SLUG (or --collection-slug)')
    RUNTIME.require(args, 'p_route_id', 'ROUTE_ID (or --route-id)')
    kwargs = compact({'collection_slug': getattr(args, 'p_collection_slug', None), 'route_id': getattr(args, 'p_route_id', None)})
    return client.routes.add_to_collection(**kwargs)


def _run_routes_remove_from_collection(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_collection_slug', 'COLLECTION_SLUG (or --collection-slug)')
    RUNTIME.require(args, 'p_route_id', 'ROUTE_ID (or --route-id)')
    kwargs = compact({'collection_slug': getattr(args, 'p_collection_slug', None), 'route_id': getattr(args, 'p_route_id', None)})
    RUNTIME.confirm(args, 'routes remove-from-collection')
    return client.routes.remove_from_collection(**kwargs)


def _run_routes_import_route(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'route_file': args.p_route_file, 'route_name': args.p_route_name, 'elevation_snapping': args.p_elevation_snapping})
    return client.routes.import_route(**kwargs)


def _run_routes_update_map_settings(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'user_countries': args.p_user_countries, 'include_user_completion': args.p_include_user_completion})
    return client.routes.update_map_settings(**kwargs)


def _run_training_plans_list_training_plans(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.training_plans.list_training_plans(**kwargs)


def _run_training_plans_get_training_plan(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.training_plans.get_training_plan(**kwargs)


def _run_training_plans_get_registration(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.training_plans.get_registration(**kwargs)


def _run_training_plans_join_training_plan(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'start_at': args.p_start_at})
    return client.training_plans.join_training_plan(**kwargs)


def _run_training_plans_leave_training_plan(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    RUNTIME.confirm(args, 'training-plans leave-training-plan')
    return client.training_plans.leave_training_plan(**kwargs)


def _run_workouts_get_workouts_home(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.workouts.get_workouts_home(**kwargs)


def _run_workouts_create_workout(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'name': args.p_name, 'description': args.p_description, 'tags': args.p_tags, 'access': args.p_access, 'recommended_route_id': args.p_recommended_route_id, 'segments': args.p_segments, 'instructions': args.p_instructions})
    return client.workouts.create_workout(**kwargs)


def _run_workouts_search_workouts(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'search_query': args.p_search_query, 'workout_tags': args.p_workout_tags, 'offset': args.p_offset})
    return client.workouts.search_workouts(**kwargs)


def _run_workouts_get_collection(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'order_by': args.p_order_by, 'order_dir': args.p_order_dir})
    return client.workouts.get_collection(**kwargs)


def _run_workouts_get_workout(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.workouts.get_workout(**kwargs)


def _run_workouts_update_workout(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'name': args.p_name, 'description': args.p_description, 'tags': args.p_tags, 'access': args.p_access, 'recommended_route_id': args.p_recommended_route_id, 'segments': args.p_segments, 'instructions': args.p_instructions})
    return client.workouts.update_workout(**kwargs)


def _run_workouts_delete_workout(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    RUNTIME.confirm(args, 'workouts delete-workout')
    return client.workouts.delete_workout(**kwargs)


def _run_workouts_get_workout_rider_detail(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_workout_id', 'WORKOUT_ID (or --workout-id)')
    kwargs = compact({'workout_id': getattr(args, 'p_workout_id', None)})
    return client.workouts.get_workout_rider_detail(**kwargs)


def _run_workouts_get_workout_options(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.workouts.get_workout_options(**kwargs)


def _run_workouts_import_workout(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'file': args.p_file})
    return client.workouts.import_workout(**kwargs)


def _run_workouts_get_workout_favorite_state(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_collection_slug', 'COLLECTION_SLUG (or --collection-slug)')
    RUNTIME.require(args, 'p_workout_id', 'WORKOUT_ID (or --workout-id)')
    kwargs = compact({'collection_slug': getattr(args, 'p_collection_slug', None), 'workout_id': getattr(args, 'p_workout_id', None)})
    return client.workouts.get_workout_favorite_state(**kwargs)


def _run_workouts_add_to_collection(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_collection_slug', 'COLLECTION_SLUG (or --collection-slug)')
    RUNTIME.require(args, 'p_workout_id', 'WORKOUT_ID (or --workout-id)')
    kwargs = compact({'collection_slug': getattr(args, 'p_collection_slug', None), 'workout_id': getattr(args, 'p_workout_id', None)})
    return client.workouts.add_to_collection(**kwargs)


def _run_workouts_remove_from_collection(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_collection_slug', 'COLLECTION_SLUG (or --collection-slug)')
    RUNTIME.require(args, 'p_workout_id', 'WORKOUT_ID (or --workout-id)')
    kwargs = compact({'collection_slug': getattr(args, 'p_collection_slug', None), 'workout_id': getattr(args, 'p_workout_id', None)})
    RUNTIME.confirm(args, 'workouts remove-from-collection')
    return client.workouts.remove_from_collection(**kwargs)

def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser."""
    common = argparse.ArgumentParser(add_help=False)
    RUNTIME.add_global_options(common, hidden=True)
    common_query = argparse.ArgumentParser(add_help=False)
    RUNTIME.add_global_options(common_query, hidden=True, shadow=('query',))
    parser = RUNTIME.parser(
        description="The data requests behind ROUVY's rider website, riders.rouvy.com. ROUVY does\nnot publish or support them; they were mapped from the website on 2026-12-19\nand may change without notice. Reads were observed; changes were taken from\nthe site's code (`x-observed: false`), and what they answer is not known.",
        epilog="credentials:\n  account: set ROUVY_ACCOUNT_EMAIL, ROUVY_ACCOUNT_PASSWORD, or run 'codapact-rouvy auth login'",
        examples=['codapact-rouvy activities get-activity ID'],
    )
    commands = parser.add_subparsers(dest="command", metavar="COMMAND", required=True)
    g_account = commands.add_parser('account', help='connect-app, disconnect-app, get-account, … (21 commands)', description="Run 'codapact-rouvy account COMMAND --help' for a command's options and examples.")
    g_account_commands = g_account.add_subparsers(dest="g_account", metavar="COMMAND", required=True)
    c = g_account_commands.add_parser('get-account', parents=[common], help='Get the signed-in rider: profile, notifications, friends, and enabled features.', description='Get the signed-in rider: profile, notifications, friends, and enabled\nfeatures.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account get-account']), formatter_class=RAW)
    c.set_defaults(handler=_run_account_get_account, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'account_get_account'})
    c = g_account_commands.add_parser('get-settings', parents=[common], help='Get profile settings: name, weight, height, units, privacy, and the values each field accepts.', description='Get profile settings: name, weight, height, units, privacy, and the values\neach field accepts.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account get-settings']), formatter_class=RAW)
    c.set_defaults(handler=_run_account_get_settings, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'account_get_settings'})
    c = g_account_commands.add_parser('update-profile', parents=[common], help='Replace the profile identity fields. A field that is left out may be cleared, so send every value.', description='Replace the profile identity fields. A field that is left out may be cleared,\nso send every value.', usage='%(prog)s --username USERNAME --country-iso-code COUNTRY_ISO_CODE --gender {MALE,FEMALE} --timezone TIMEZONE --language LANGUAGE [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account update-profile --username USERNAME --country-iso-code COUNTRY_ISO_CODE --gender MALE --timezone TIMEZONE --language LANGUAGE', 'codapact-rouvy account update-profile --username USERNAME --country-iso-code COUNTRY_ISO_CODE --gender MALE --timezone TIMEZONE --language LANGUAGE --dry-run']), formatter_class=RAW)
    c.add_argument('--current-username', dest='p_current_username', metavar='CURRENT_USERNAME')
    c.add_argument('--username', dest='p_username', metavar='USERNAME', required=True, help='4 to 25 letters, digits, dots, hyphens, or underscores.')
    c.add_argument('--first-name', dest='p_first_name', metavar='FIRST_NAME')
    c.add_argument('--last-name', dest='p_last_name', metavar='LAST_NAME')
    c.add_argument('--country-iso-code', dest='p_country_iso_code', metavar='COUNTRY_ISO_CODE', required=True, help='Two-letter country code.')
    c.add_argument('--gender', dest='p_gender', choices=['MALE', 'FEMALE'], required=True)
    c.add_argument('--date-of-birth', dest='p_date_of_birth', metavar='YYYY-MM-DD')
    c.add_argument('--timezone', dest='p_timezone', metavar='TIMEZONE', required=True, help='An IANA time zone, such as Europe/Prague.')
    c.add_argument('--language', dest='p_language', metavar='LANGUAGE', required=True)
    c.set_defaults(handler=_run_account_update_profile, flags={'body.current_username': '--current-username', 'body.username': '--username', 'body.first_name': '--first-name', 'body.last_name': '--last-name', 'body.country_iso_code': '--country-iso-code', 'body.gender': '--gender', 'body.date_of_birth': '--date-of-birth', 'body.timezone': '--timezone', 'body.language': '--language'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'account_update_profile'})
    c = g_account_commands.add_parser('update-body-metrics', parents=[common], help='Set weight (kg), height (cm), and the unit system. ROUVY requires all three.', description='Set weight (kg), height (cm), and the unit system. ROUVY requires all three.', usage='%(prog)s --weight WEIGHT --height HEIGHT --units {METRIC,IMPERIAL} [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account update-body-metrics --weight WEIGHT --height HEIGHT --units METRIC', 'codapact-rouvy account update-body-metrics --weight WEIGHT --height HEIGHT --units METRIC --dry-run']), formatter_class=RAW)
    c.add_argument('--weight', dest='p_weight', type=number, metavar='WEIGHT', required=True, help='Kilograms.')
    c.add_argument('--height', dest='p_height', type=number, metavar='HEIGHT', required=True, help='Centimeters.')
    c.add_argument('--units', dest='p_units', choices=['METRIC', 'IMPERIAL'], required=True)
    c.set_defaults(handler=_run_account_update_body_metrics, flags={'body.weight': '--weight', 'body.height': '--height', 'body.units': '--units'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'account_update_body_metrics'})
    c = g_account_commands.add_parser('update-privacy', parents=[common], help='Make the account public or private.', description='Make the account public or private.', usage='%(prog)s --privacy {PUBLIC,PRIVATE} [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account update-privacy --privacy PUBLIC', 'codapact-rouvy account update-privacy --privacy PUBLIC --dry-run']), formatter_class=RAW)
    c.add_argument('--privacy', dest='p_privacy', choices=['PUBLIC', 'PRIVATE'], required=True)
    c.set_defaults(handler=_run_account_update_privacy, flags={'body.privacy': '--privacy'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'account_update_privacy'})
    c = g_account_commands.add_parser('upload-avatar', parents=[common], help='Replace the profile picture.', description='Replace the profile picture.', usage='%(prog)s --avatar AVATAR [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account upload-avatar --avatar AVATAR', 'codapact-rouvy account upload-avatar --avatar AVATAR --dry-run']), formatter_class=RAW)
    c.add_argument('--avatar', dest='p_avatar', type=binary_value, metavar='AVATAR', required=True, help='A picture. On the command line: @PATH.')
    c.set_defaults(handler=_run_account_upload_avatar, flags={'body.avatar': '--avatar'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'account_upload_avatar'})
    c = g_account_commands.add_parser('get-zones', parents=[common], help='Get FTP, maximum heart rate, and the training zones.', description='Get FTP, maximum heart rate, and the training zones.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account get-zones']), formatter_class=RAW)
    c.set_defaults(handler=_run_account_get_zones, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'account_get_zones'})
    c = g_account_commands.add_parser('update-zones', parents=[common], help='Set FTP or maximum heart rate together with its zone limits (percent).', description='Set FTP or maximum heart rate together with its zone limits (percent).', usage='%(prog)s --type {power,heartRate} --zones ZONES [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account update-zones --type power --zones ZONES', 'codapact-rouvy account update-zones --type power --zones ZONES --dry-run']), formatter_class=RAW)
    c.add_argument('--type', dest='p_type', choices=['power', 'heartRate'], required=True)
    c.add_argument('--zones', dest='p_zones', action="append", type=number, metavar='ZONES', required=True, help='Upper limits of the zones, as percentages of FTP or maximum heart rate.')
    c.add_argument('--old-value', dest='p_old_value', type=number, metavar='OLD_VALUE', help='The current value.')
    c.add_argument('--value', dest='p_value', type=number, metavar='VALUE', help='FTP in watts, or maximum heart rate.')
    c.add_argument('--ftp-source', dest='p_ftp_source', choices=['ESTIMATED', 'MANUAL'])
    c.set_defaults(handler=_run_account_update_zones, flags={'body.type': '--type', 'body.zones': '--zones', 'body.old_value': '--old-value', 'body.value': '--value', 'body.ftp_source': '--ftp-source'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'account_update_zones'})
    c = g_account_commands.add_parser('list-connected-apps', parents=[common], help='List linked services such as Strava and Garmin, and apps with access to the account.', description='List linked services such as Strava and Garmin, and apps with access to the\naccount.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account list-connected-apps']), formatter_class=RAW)
    c.set_defaults(handler=_run_account_list_connected_apps, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'account_list_connected_apps'})
    c = g_account_commands.add_parser('connect-app', parents=[common], help='Start linking a service. The result holds the address where the rider gives consent.', description='Start linking a service. The result holds the address where the rider gives\nconsent.', usage='%(prog)s PROVIDER_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account connect-app PROVIDER_ID --redirect-url REDIRECT_URL', 'codapact-rouvy account connect-app PROVIDER_ID --redirect-url REDIRECT_URL --dry-run']), formatter_class=RAW)
    c.add_argument('p_provider_id', metavar='PROVIDER_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--provider-id', dest='p_provider_id', default=argparse.SUPPRESS, metavar='PROVIDER_ID', help='same as PROVIDER_ID')
    c.add_argument('--redirect-url', dest='p_redirect_url', metavar='REDIRECT_URL')
    c.set_defaults(handler=_run_account_connect_app, flags={'provider_id': '--provider-id', 'body.redirect_url': '--redirect-url'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'account_connect_app', 'requires_one_of': [['--redirect-url']]})
    c = g_account_commands.add_parser('disconnect-app', parents=[common], help='Unlink a service.', description='Unlink a service.', usage='%(prog)s PROVIDER_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account disconnect-app PROVIDER_ID --dry-run', 'codapact-rouvy account disconnect-app PROVIDER_ID --yes']), formatter_class=RAW)
    c.add_argument('p_provider_id', metavar='PROVIDER_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--provider-id', dest='p_provider_id', default=argparse.SUPPRESS, metavar='PROVIDER_ID', help='same as PROVIDER_ID')
    c.add_argument('--redirect-url', dest='p_redirect_url', metavar='REDIRECT_URL')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_account_disconnect_app, flags={'provider_id': '--provider-id', 'redirect_url': '--redirect-url'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'account_disconnect_app'})
    c = g_account_commands.add_parser('set-app-sync', parents=[common], help='Turn automatic activity upload to a service on or off.', description='Turn automatic activity upload to a service on or off.', usage='%(prog)s PROVIDER_ID --sync [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account set-app-sync PROVIDER_ID --sync', 'codapact-rouvy account set-app-sync PROVIDER_ID --sync --dry-run']), formatter_class=RAW)
    c.add_argument('p_provider_id', metavar='PROVIDER_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--provider-id', dest='p_provider_id', default=argparse.SUPPRESS, metavar='PROVIDER_ID', help='same as PROVIDER_ID')
    c.add_argument('--sync', dest='p_sync', action=argparse.BooleanOptionalAction, required=True)
    c.set_defaults(handler=_run_account_set_app_sync, flags={'provider_id': '--provider-id', 'body.sync': '--sync'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'account_set_app_sync'})
    c = g_account_commands.add_parser('set-app-description', parents=[common], help='Turn generated activity descriptions for a service on or off.', description='Turn generated activity descriptions for a service on or off.', usage='%(prog)s PROVIDER_ID --generate-description [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account set-app-description PROVIDER_ID --generate-description', 'codapact-rouvy account set-app-description PROVIDER_ID --generate-description --dry-run']), formatter_class=RAW)
    c.add_argument('p_provider_id', metavar='PROVIDER_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--provider-id', dest='p_provider_id', default=argparse.SUPPRESS, metavar='PROVIDER_ID', help='same as PROVIDER_ID')
    c.add_argument('--generate-description', dest='p_generate_description', action=argparse.BooleanOptionalAction, required=True)
    c.set_defaults(handler=_run_account_set_app_description, flags={'provider_id': '--provider-id', 'body.generate_description': '--generate-description'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'account_set_app_description'})
    c = g_account_commands.add_parser('revoke-external-app', parents=[common], help="Revoke an external app's access to the account.", description="Revoke an external app's access to the account.", usage='%(prog)s GRANT_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account revoke-external-app GRANT_ID --dry-run', 'codapact-rouvy account revoke-external-app GRANT_ID --yes']), formatter_class=RAW)
    c.add_argument('p_grant_id', metavar='GRANT_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--grant-id', dest='p_grant_id', default=argparse.SUPPRESS, metavar='GRANT_ID', help='same as GRANT_ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_account_revoke_external_app, flags={'grant_id': '--grant-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'account_revoke_external_app'})
    c = g_account_commands.add_parser('list-connected-devices', parents=[common], help='List devices signed in to the account.', description='List devices signed in to the account.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account list-connected-devices']), formatter_class=RAW)
    c.set_defaults(handler=_run_account_list_connected_devices, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'account_list_connected_devices'})
    c = g_account_commands.add_parser('remove-device', parents=[common], help='Sign a device out of the account.', description='Sign a device out of the account.', usage='%(prog)s DEVICE_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account remove-device DEVICE_ID --dry-run', 'codapact-rouvy account remove-device DEVICE_ID --yes']), formatter_class=RAW)
    c.add_argument('p_device_id', metavar='DEVICE_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--device-id', dest='p_device_id', default=argparse.SUPPRESS, metavar='DEVICE_ID', help='same as DEVICE_ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_account_remove_device, flags={'device_id': '--device-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'account_remove_device'})
    c = g_account_commands.add_parser('get-notification-settings', parents=[common], help='Get notification settings and muted riders.', description='Get notification settings and muted riders.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account get-notification-settings']), formatter_class=RAW)
    c.set_defaults(handler=_run_account_get_notification_settings, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'account_get_notification_settings'})
    c = g_account_commands.add_parser('mark-notifications-seen', parents=[common], help='Mark notifications as seen.', description='Mark notifications as seen.', usage='%(prog)s --notification-ids NOTIFICATION_IDS [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account mark-notifications-seen --notification-ids NOTIFICATION_IDS', 'codapact-rouvy account mark-notifications-seen --notification-ids NOTIFICATION_IDS --dry-run']), formatter_class=RAW)
    c.add_argument('--notification-ids', dest='p_notification_ids', action="append", metavar='NOTIFICATION_IDS', required=True)
    c.set_defaults(handler=_run_account_mark_notifications_seen, flags={'body.notification_ids': '--notification-ids'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'account_mark_notifications_seen'})
    c = g_account_commands.add_parser('mute-user', parents=[common], help="Mute a rider's event invitations.", description="Mute a rider's event invitations.", usage='%(prog)s MUTED_UID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account mute-user MUTED_UID', 'codapact-rouvy account mute-user MUTED_UID --dry-run']), formatter_class=RAW)
    c.add_argument('p_muted_uid', metavar='MUTED_UID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--muted-uid', dest='p_muted_uid', default=argparse.SUPPRESS, metavar='MUTED_UID', help='same as MUTED_UID')
    c.set_defaults(handler=_run_account_mute_user, flags={'muted_uid': '--muted-uid'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'account_mute_user'})
    c = g_account_commands.add_parser('unmute-user', parents=[common], help='Unmute a rider.', description='Unmute a rider.', usage='%(prog)s MUTED_UID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account unmute-user MUTED_UID --dry-run', 'codapact-rouvy account unmute-user MUTED_UID --yes']), formatter_class=RAW)
    c.add_argument('p_muted_uid', metavar='MUTED_UID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--muted-uid', dest='p_muted_uid', default=argparse.SUPPRESS, metavar='MUTED_UID', help='same as MUTED_UID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_account_unmute_user, flags={'muted_uid': '--muted-uid'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'account_unmute_user'})
    c = g_account_commands.add_parser('import-career-data', parents=[common], help='Send career totals from another platform for review, with a screenshot (3 MB at most).', description='Send career totals from another platform for review, with a screenshot (3 MB\nat most).', usage='%(prog)s --units {METRIC,IMPERIAL} --total-distance TOTAL_DISTANCE --total-elevation TOTAL_ELEVATION --screenshot SCREENSHOT [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy account import-career-data --units METRIC --total-distance TOTAL_DISTANCE --total-elevation TOTAL_ELEVATION --screenshot SCREENSHOT', 'codapact-rouvy account import-career-data --units METRIC --total-distance TOTAL_DISTANCE --total-elevation TOTAL_ELEVATION --screenshot SCREENSHOT --dry-run']), formatter_class=RAW)
    c.add_argument('--units', dest='p_units', choices=['METRIC', 'IMPERIAL'], required=True)
    c.add_argument('--total-distance', dest='p_total_distance', type=number, metavar='TOTAL_DISTANCE', required=True)
    c.add_argument('--total-elevation', dest='p_total_elevation', type=number, metavar='TOTAL_ELEVATION', required=True)
    c.add_argument('--screenshot', dest='p_screenshot', type=binary_value, metavar='SCREENSHOT', required=True, help='A picture. On the command line: @PATH.')
    c.set_defaults(handler=_run_account_import_career_data, flags={'body.units': '--units', 'body.total_distance': '--total-distance', 'body.total_elevation': '--total-elevation', 'body.screenshot': '--screenshot'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'account_import_career_data'})
    g_activities = commands.add_parser('activities', help='delete-activity, download-images, get-activity, … (9 commands)', description="Run 'codapact-rouvy activities COMMAND --help' for a command's options and examples.")
    g_activities_commands = g_activities.add_subparsers(dest="g_activities", metavar="COMMAND", required=True)
    c = g_activities_commands.add_parser('get-feed', parents=[common], help='Get the home feed: recent activities, career, training insights, and statistics.', description='Get the home feed: recent activities, career, training insights, and\nstatistics.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy activities get-feed']), formatter_class=RAW)
    c.set_defaults(handler=_run_activities_get_feed, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'activities_get_feed'})
    c = g_activities_commands.add_parser('list-feed-activities', parents=[common], help='List more feed activities. `activities` is the feed filter, such as `all`.', description='List more feed activities. `activities` is the feed filter, such as `all`.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy activities list-feed-activities']), formatter_class=RAW)
    c.add_argument('--activities', dest='p_activities', metavar='ACTIVITIES')
    c.add_argument('--offset', dest='p_offset', type=integer, metavar='OFFSET', help='How many items to skip.')
    c.set_defaults(handler=_run_activities_list_feed_activities, flags={'activities': '--activities', 'offset': '--offset'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'activities_list_feed_activities'})
    c = g_activities_commands.add_parser('list-activities', parents=[common], help='List indoor activities, newest first, 15 at a time.', description='List indoor activities, newest first, 15 at a time.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy activities list-activities']), formatter_class=RAW)
    c.add_argument('--offset', dest='p_offset', type=integer, metavar='OFFSET', help='How many items to skip.')
    c.add_argument('--title-search', dest='p_title_search', metavar='TITLE_SEARCH')
    c.add_argument('--firebase-uid', dest='p_firebase_uid', metavar='FIREBASE_UID', help="A rider's ID; your own when left out.")
    c.set_defaults(handler=_run_activities_list_activities, flags={'offset': '--offset', 'title_search': '--title-search', 'firebase_uid': '--firebase-uid'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'activities_list_activities'})
    c = g_activities_commands.add_parser('list-outdoor-activities', parents=[common], help='List outdoor activities, newest first, 15 at a time.', description='List outdoor activities, newest first, 15 at a time.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy activities list-outdoor-activities']), formatter_class=RAW)
    c.add_argument('--offset', dest='p_offset', type=integer, metavar='OFFSET', help='How many items to skip.')
    c.add_argument('--firebase-uid', dest='p_firebase_uid', metavar='FIREBASE_UID', help="A rider's ID; your own when left out.")
    c.set_defaults(handler=_run_activities_list_outdoor_activities, flags={'offset': '--offset', 'firebase_uid': '--firebase-uid'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'activities_list_outdoor_activities'})
    c = g_activities_commands.add_parser('get-activity', parents=[common], help='Get one activity with its time series, laps, and segments.', description='Get one activity with its time series, laps, and segments.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy activities get-activity ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_activities_get_activity, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'activities_get_activity'})
    c = g_activities_commands.add_parser('get-month-stats', parents=[common], help='Get weekly totals for a month.', description='Get weekly totals for a month.', usage='%(prog)s --year YEAR --month MONTH [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy activities get-month-stats --year YEAR --month MONTH']), formatter_class=RAW)
    c.add_argument('--year', dest='p_year', type=integer, metavar='YEAR', required=True, help='Four-digit year.')
    c.add_argument('--month', dest='p_month', type=integer, metavar='MONTH', required=True, help='Month, 1 to 12.')
    c.set_defaults(handler=_run_activities_get_month_stats, flags={'year': '--year', 'month': '--month'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'activities_get_month_stats'})
    c = g_activities_commands.add_parser('delete-activity', parents=[common], help='Delete an activity. This cannot be undone.', description='Delete an activity. This cannot be undone.', usage='%(prog)s ACTIVITY_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy activities delete-activity ACTIVITY_ID --dry-run', 'codapact-rouvy activities delete-activity ACTIVITY_ID --yes']), formatter_class=RAW)
    c.add_argument('p_activity_id', metavar='ACTIVITY_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--activity-id', dest='p_activity_id', default=argparse.SUPPRESS, metavar='ACTIVITY_ID', help='same as ACTIVITY_ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_activities_delete_activity, flags={'activity_id': '--activity-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'activities_delete_activity'})
    c = g_activities_commands.add_parser('share-activity', parents=[common], help='Upload an activity to a linked service.', description='Upload an activity to a linked service.', usage='%(prog)s ACTIVITY_ID --provider-id PROVIDER_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy activities share-activity ACTIVITY_ID --provider-id PROVIDER_ID', 'codapact-rouvy activities share-activity ACTIVITY_ID --provider-id PROVIDER_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_activity_id', metavar='ACTIVITY_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--activity-id', dest='p_activity_id', default=argparse.SUPPRESS, metavar='ACTIVITY_ID', help='same as ACTIVITY_ID')
    c.add_argument('--provider-id', dest='p_provider_id', metavar='PROVIDER_ID', required=True)
    c.set_defaults(handler=_run_activities_share_activity, flags={'activity_id': '--activity-id', 'body.provider_id': '--provider-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'activities_share_activity'})
    c = g_activities_commands.add_parser('download-images', parents=[common], help="Download an activity's pictures as a ZIP file.", description="Mapped from the site's code; its answer has not been observed.", usage='%(prog)s ID --filename FILENAME [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy activities download-images ID --filename FILENAME']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--filename', dest='p_filename', metavar='FILENAME', required=True)
    c.set_defaults(handler=_run_activities_download_images, flags={'id': '--id', 'filename': '--filename'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'activities_download_images'})
    g_assistant = commands.add_parser('assistant', help='ask-assistant, clear-assistant', description="Run 'codapact-rouvy assistant COMMAND --help' for a command's options and examples.")
    g_assistant_commands = g_assistant.add_subparsers(dest="g_assistant", metavar="COMMAND", required=True)
    c = g_assistant_commands.add_parser('ask-assistant', parents=[common], help="Ask ROUVY's support assistant.", description="Ask ROUVY's support assistant.", usage='%(prog)s --message MESSAGE [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy assistant ask-assistant --message MESSAGE', 'codapact-rouvy assistant ask-assistant --message MESSAGE --dry-run']), formatter_class=RAW)
    c.add_argument('--message', dest='p_message', metavar='MESSAGE', required=True)
    c.set_defaults(handler=_run_assistant_ask_assistant, flags={'body.message': '--message'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'assistant_ask_assistant'})
    c = g_assistant_commands.add_parser('clear-assistant', parents=[common], help='Forget the conversation with the support assistant.', description='Forget the conversation with the support assistant.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy assistant clear-assistant --dry-run', 'codapact-rouvy assistant clear-assistant --yes']), formatter_class=RAW)
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_assistant_clear_assistant, flags={}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'assistant_clear_assistant'})
    g_calendar = commands.add_parser('calendar', help='create-entry, delete-entry, get-calendar, … (6 commands)', description="Run 'codapact-rouvy calendar COMMAND --help' for a command's options and examples.")
    g_calendar_commands = g_calendar.add_subparsers(dest="g_calendar", metavar="COMMAND", required=True)
    c = g_calendar_commands.add_parser('get-calendar', parents=[common], help='Get the training calendar: planned and finished entries, and suggestions.', description='Get the training calendar: planned and finished entries, and suggestions.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy calendar get-calendar']), formatter_class=RAW)
    c.add_argument('--year', dest='p_year', type=integer, metavar='YEAR', help='Four-digit year.')
    c.add_argument('--month', dest='p_month', type=integer, metavar='MONTH', help='Month, 1 to 12.')
    c.add_argument('--week', dest='p_week', type=integer, metavar='WEEK')
    c.set_defaults(handler=_run_calendar_get_calendar, flags={'year': '--year', 'month': '--month', 'week': '--week'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'calendar_get_calendar'})
    c = g_calendar_commands.add_parser('list-scheduled-entries', parents=[common], help="List a month's planned entries.", description="List a month's planned entries.", usage='%(prog)s --current-year CURRENT_YEAR --current-month CURRENT_MONTH [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy calendar list-scheduled-entries --current-year CURRENT_YEAR --current-month CURRENT_MONTH']), formatter_class=RAW)
    c.add_argument('--current-year', dest='p_current_year', type=integer, metavar='CURRENT_YEAR', required=True, help='Four-digit year.')
    c.add_argument('--current-month', dest='p_current_month', type=integer, metavar='CURRENT_MONTH', required=True, help='Month, 1 to 12.')
    c.set_defaults(handler=_run_calendar_list_scheduled_entries, flags={'current_year': '--current-year', 'current_month': '--current-month'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'calendar_list_scheduled_entries'})
    c = g_calendar_commands.add_parser('create-entry', parents=[common], help='Plan a route or workout.', description='Plan a route or workout.', usage='%(prog)s --entity-type {ROUTE,WORKOUT} --entity-id ENTITY_ID --schedule-at SCHEDULE_AT [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy calendar create-entry --entity-type ROUTE --entity-id ENTITY_ID --schedule-at SCHEDULE_AT', 'codapact-rouvy calendar create-entry --entity-type ROUTE --entity-id ENTITY_ID --schedule-at SCHEDULE_AT --dry-run']), formatter_class=RAW)
    c.add_argument('--entity-type', dest='p_entity_type', choices=['ROUTE', 'WORKOUT'], required=True)
    c.add_argument('--entity-id', dest='p_entity_id', metavar='ENTITY_ID', required=True)
    c.add_argument('--schedule-at', dest='p_schedule_at', metavar='SCHEDULE_AT', required=True, help='Date and time, such as 2027-03-01T17:00:00.000Z.')
    c.set_defaults(handler=_run_calendar_create_entry, flags={'body.entity_type': '--entity-type', 'body.entity_id': '--entity-id', 'body.schedule_at': '--schedule-at'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'calendar_create_entry'})
    c = g_calendar_commands.add_parser('search-items', parents=[common], help='Search routes or workouts to plan.', description='Search routes or workouts to plan.', usage='%(prog)s --search-query SEARCH_QUERY --search-type {routes,workouts} [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy calendar search-items --search-query SEARCH_QUERY --search-type routes']), formatter_class=RAW)
    c.add_argument('--search-query', dest='p_search_query', metavar='SEARCH_QUERY', required=True)
    c.add_argument('--search-type', dest='p_search_type', choices=['routes', 'workouts'], required=True)
    c.set_defaults(handler=_run_calendar_search_items, flags={'search_query': '--search-query', 'search_type': '--search-type'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'calendar_search_items'})
    c = g_calendar_commands.add_parser('reschedule-entry', parents=[common], help='Move a planned entry to another time.', description='Move a planned entry to another time.', usage='%(prog)s CALENDAR_ENTRY_UID --new-schedule-at NEW_SCHEDULE_AT [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy calendar reschedule-entry CALENDAR_ENTRY_UID --new-schedule-at NEW_SCHEDULE_AT', 'codapact-rouvy calendar reschedule-entry CALENDAR_ENTRY_UID --new-schedule-at NEW_SCHEDULE_AT --dry-run']), formatter_class=RAW)
    c.add_argument('p_calendar_entry_uid', metavar='CALENDAR_ENTRY_UID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--calendar-entry-uid', dest='p_calendar_entry_uid', default=argparse.SUPPRESS, metavar='CALENDAR_ENTRY_UID', help='same as CALENDAR_ENTRY_UID')
    c.add_argument('--new-schedule-at', dest='p_new_schedule_at', metavar='NEW_SCHEDULE_AT', required=True, help='Date and time, such as 2027-03-01T17:00:00.000Z.')
    c.add_argument('--current-schedule-at', dest='p_current_schedule_at', metavar='CURRENT_SCHEDULE_AT')
    c.add_argument('--time-offset-ms', dest='p_time_offset_ms', type=integer, metavar='TIME_OFFSET_MS')
    c.set_defaults(handler=_run_calendar_reschedule_entry, flags={'calendar_entry_uid': '--calendar-entry-uid', 'body.new_schedule_at': '--new-schedule-at', 'body.current_schedule_at': '--current-schedule-at', 'body.time_offset_ms': '--time-offset-ms'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'calendar_reschedule_entry'})
    c = g_calendar_commands.add_parser('delete-entry', parents=[common], help='Remove a planned entry.', description='Remove a planned entry.', usage='%(prog)s CALENDAR_ENTRY_UID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy calendar delete-entry CALENDAR_ENTRY_UID --dry-run', 'codapact-rouvy calendar delete-entry CALENDAR_ENTRY_UID --yes']), formatter_class=RAW)
    c.add_argument('p_calendar_entry_uid', metavar='CALENDAR_ENTRY_UID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--calendar-entry-uid', dest='p_calendar_entry_uid', default=argparse.SUPPRESS, metavar='CALENDAR_ENTRY_UID', help='same as CALENDAR_ENTRY_UID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_calendar_delete_entry, flags={'calendar_entry_uid': '--calendar-entry-uid'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'calendar_delete_entry'})
    g_challenges = commands.add_parser('challenges', help='finish-club-challenge-picks, get-challenge, get-challenges-home, … (17 commands)', description="Run 'codapact-rouvy challenges COMMAND --help' for a command's options and examples.")
    g_challenges_commands = g_challenges.add_subparsers(dest="g_challenges", metavar="COMMAND", required=True)
    c = g_challenges_commands.add_parser('get-challenges-home', parents=[common], help='Get the challenges page: available, long-term, club, and finished challenges.', description='Get the challenges page: available, long-term, club, and finished challenges.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy challenges get-challenges-home']), formatter_class=RAW)
    c.set_defaults(handler=_run_challenges_get_challenges_home, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'challenges_get_challenges_home'})
    c = g_challenges_commands.add_parser('list-challenges', parents=[common], help='List challenges by status.', description='List challenges by status.', usage='%(prog)s STATUS [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy challenges list-challenges STATUS']), formatter_class=RAW)
    c.add_argument('p_status', metavar='STATUS', nargs='?', default=argparse.SUPPRESS, choices=['available', 'open', 'finished'])
    c.add_argument('--status', dest='p_status', default=argparse.SUPPRESS, choices=['available', 'open', 'finished'], help='same as STATUS')
    c.set_defaults(handler=_run_challenges_list_challenges, flags={'status': '--status'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'challenges_list_challenges'})
    c = g_challenges_commands.add_parser('get-challenge', parents=[common], help='Get one challenge.', description='Get one challenge.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy challenges get-challenge ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_challenges_get_challenge, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'challenges_get_challenge'})
    c = g_challenges_commands.add_parser('get-results', parents=[common], help="Get a challenge's results.", description="Get a challenge's results.", usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy challenges get-results ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--category', dest='p_category', choices=['MALE', 'FEMALE'], help='Only men or only women.')
    c.add_argument('--age-group', dest='p_age_group', choices=['17-29', '30-39', '40-49', '50-59', '60+'], help='Only riders of this age group.')
    c.add_argument('--friends-only', dest='p_friends_only', action=argparse.BooleanOptionalAction, help='Only riders who are your friends.')
    c.add_argument('--page', dest='p_page', type=integer, metavar='PAGE', help='Page number, from 1.')
    c.set_defaults(handler=_run_challenges_get_results, flags={'id': '--id', 'category': '--category', 'age_group': '--age-group', 'friends_only': '--friends-only', 'page': '--page'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'challenges_get_results'})
    c = g_challenges_commands.add_parser('join-challenge', parents=[common], help='Join a challenge.', description='Join a challenge.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy challenges join-challenge ID', 'codapact-rouvy challenges join-challenge ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_challenges_join_challenge, flags={'id': '--id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'challenges_join_challenge'})
    c = g_challenges_commands.add_parser('leave-challenge', parents=[common], help='Leave a challenge.', description='Leave a challenge.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy challenges leave-challenge ID --dry-run', 'codapact-rouvy challenges leave-challenge ID --yes']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_challenges_leave_challenge, flags={'id': '--id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'challenges_leave_challenge'})
    c = g_challenges_commands.add_parser('get-long-term-challenge', parents=[common], help='Get a long-term challenge and its stages.', description='Get a long-term challenge and its stages.', usage='%(prog)s SLUG [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy challenges get-long-term-challenge SLUG']), formatter_class=RAW)
    c.add_argument('p_slug', metavar='SLUG', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--slug', dest='p_slug', default=argparse.SUPPRESS, metavar='SLUG', help='same as SLUG')
    c.set_defaults(handler=_run_challenges_get_long_term_challenge, flags={'slug': '--slug'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'challenges_get_long_term_challenge'})
    c = g_challenges_commands.add_parser('join-long-term-challenge', parents=[common], help='Join a long-term challenge.', description='Join a long-term challenge.', usage='%(prog)s SLUG [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy challenges join-long-term-challenge SLUG', 'codapact-rouvy challenges join-long-term-challenge SLUG --dry-run']), formatter_class=RAW)
    c.add_argument('p_slug', metavar='SLUG', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--slug', dest='p_slug', default=argparse.SUPPRESS, metavar='SLUG', help='same as SLUG')
    c.set_defaults(handler=_run_challenges_join_long_term_challenge, flags={'slug': '--slug'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'challenges_join_long_term_challenge'})
    c = g_challenges_commands.add_parser('get-community-challenge', parents=[common], help='Get the community challenge.', description='Get the community challenge.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy challenges get-community-challenge']), formatter_class=RAW)
    c.set_defaults(handler=_run_challenges_get_community_challenge, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'challenges_get_community_challenge'})
    c = g_challenges_commands.add_parser('list-community-contributors', parents=[common], help='List riders by their contribution to the community challenge.', description='List riders by their contribution to the community challenge.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy challenges list-community-contributors']), formatter_class=RAW)
    c.add_argument('--category', dest='p_category', choices=['MALE', 'FEMALE'], help='Only men or only women.')
    c.add_argument('--age-group', dest='p_age_group', choices=['17-29', '30-39', '40-49', '50-59', '60+'], help='Only riders of this age group.')
    c.add_argument('--friends-only', dest='p_friends_only', action=argparse.BooleanOptionalAction, help='Only riders who are your friends.')
    c.add_argument('--page', dest='p_page', type=integer, metavar='PAGE', help='Page number, from 1.')
    c.set_defaults(handler=_run_challenges_list_community_contributors, flags={'category': '--category', 'age_group': '--age-group', 'friends_only': '--friends-only', 'page': '--page'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'challenges_list_community_contributors'})
    c = g_challenges_commands.add_parser('join-community-challenge', parents=[common], help='Join the community challenge.', description='Join the community challenge.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy challenges join-community-challenge', 'codapact-rouvy challenges join-community-challenge --dry-run']), formatter_class=RAW)
    c.set_defaults(handler=_run_challenges_join_community_challenge, flags={}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'challenges_join_community_challenge'})
    c = g_challenges_commands.add_parser('get-club-challenge', parents=[common], help="Get a club challenge and your club's progress.", description="Get a club challenge and your club's progress.", usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy challenges get-club-challenge ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_challenges_get_club_challenge, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'challenges_get_club_challenge'})
    c = g_challenges_commands.add_parser('list-club-challenge-members', parents=[common], help='List club members in a club challenge.', description='List club members in a club challenge.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy challenges list-club-challenge-members ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_challenges_list_club_challenge_members, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'challenges_list_club_challenge_members'})
    c = g_challenges_commands.add_parser('pick-club-challenge-route', parents=[common], help='Pick a route in a club challenge.', description='Pick a route in a club challenge.', usage='%(prog)s ID ROUTE_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy challenges pick-club-challenge-route ID ROUTE_ID', 'codapact-rouvy challenges pick-club-challenge-route ID ROUTE_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_route_id', metavar='ROUTE_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--route-id', dest='p_route_id', default=argparse.SUPPRESS, metavar='ROUTE_ID', help='same as ROUTE_ID')
    c.set_defaults(handler=_run_challenges_pick_club_challenge_route, flags={'id': '--id', 'route_id': '--route-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'challenges_pick_club_challenge_route'})
    c = g_challenges_commands.add_parser('release-club-challenge-route', parents=[common], help='Release a route in a club challenge.', description='Release a route in a club challenge.', usage='%(prog)s ID ROUTE_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy challenges release-club-challenge-route ID ROUTE_ID --dry-run', 'codapact-rouvy challenges release-club-challenge-route ID ROUTE_ID --yes']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_route_id', metavar='ROUTE_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--route-id', dest='p_route_id', default=argparse.SUPPRESS, metavar='ROUTE_ID', help='same as ROUTE_ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_challenges_release_club_challenge_route, flags={'id': '--id', 'route_id': '--route-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'challenges_release_club_challenge_route'})
    c = g_challenges_commands.add_parser('finish-club-challenge-picks', parents=[common], help='Mark your picks in a club challenge as done.', description='Mark your picks in a club challenge as done.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy challenges finish-club-challenge-picks ID', 'codapact-rouvy challenges finish-club-challenge-picks ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_challenges_finish_club_challenge_picks, flags={'id': '--id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'challenges_finish_club_challenge_picks'})
    c = g_challenges_commands.add_parser('poke-club-member', parents=[common], help='Remind a club member to pick a route.', description='Remind a club member to pick a route.', usage='%(prog)s ID TARGET_UID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy challenges poke-club-member ID TARGET_UID', 'codapact-rouvy challenges poke-club-member ID TARGET_UID --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_target_uid', metavar='TARGET_UID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--target-uid', dest='p_target_uid', default=argparse.SUPPRESS, metavar='TARGET_UID', help='same as TARGET_UID')
    c.set_defaults(handler=_run_challenges_poke_club_member, flags={'id': '--id', 'target_uid': '--target-uid'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'challenges_poke_club_member'})
    g_community = commands.add_parser('community', help='get-content-previews, get-explore, get-voting, … (5 commands)', description="Run 'codapact-rouvy community COMMAND --help' for a command's options and examples.")
    g_community_commands = g_community.add_subparsers(dest="g_community", metavar="COMMAND", required=True)
    c = g_community_commands.add_parser('get-voting', parents=[common], help='Get the current and past community polls.', description='Get the current and past community polls.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy community get-voting']), formatter_class=RAW)
    c.set_defaults(handler=_run_community_get_voting, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'community_get_voting'})
    c = g_community_commands.add_parser('vote', parents=[common], help='Vote in a community poll.', description='Vote in a community poll.', usage='%(prog)s POLL_ID --option-id OPTION_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy community vote POLL_ID --option-id OPTION_ID', 'codapact-rouvy community vote POLL_ID --option-id OPTION_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_poll_id', metavar='POLL_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--poll-id', dest='p_poll_id', default=argparse.SUPPRESS, metavar='POLL_ID', help='same as POLL_ID')
    c.add_argument('--option-id', dest='p_option_id', metavar='OPTION_ID', required=True)
    c.set_defaults(handler=_run_community_vote, flags={'poll_id': '--poll-id', 'body.option_id': '--option-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'community_vote'})
    c = g_community_commands.add_parser('hide-poll', parents=[common], help="Hide a poll's banner.", description="Hide a poll's banner.", usage='%(prog)s POLL_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy community hide-poll POLL_ID', 'codapact-rouvy community hide-poll POLL_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_poll_id', metavar='POLL_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--poll-id', dest='p_poll_id', default=argparse.SUPPRESS, metavar='POLL_ID', help='same as POLL_ID')
    c.set_defaults(handler=_run_community_hide_poll, flags={'poll_id': '--poll-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'community_hide_poll'})
    c = g_community_commands.add_parser('get-explore', parents=[common], help='Get the page that introduces ROUVY features.', description='Get the page that introduces ROUVY features.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy community get-explore']), formatter_class=RAW)
    c.set_defaults(handler=_run_community_get_explore, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'community_get_explore'})
    c = g_community_commands.add_parser('get-content-previews', parents=[common], help='Get titles and pictures for references such as `route:317424`.', description='Get titles and pictures for references such as `route:317424`.', usage='%(prog)s --refs REFS [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy community get-content-previews --refs REFS']), formatter_class=RAW)
    c.add_argument('--refs', dest='p_refs', action="append", metavar='REFS', required=True)
    c.set_defaults(handler=_run_community_get_content_previews, flags={'refs': '--refs'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'community_get_content_previews'})
    g_events = commands.add_parser('events', help='accept-invitation, create-event, decline-invitation, … (19 commands)', description="Run 'codapact-rouvy events COMMAND --help' for a command's options and examples.")
    g_events_commands = g_events.add_subparsers(dest="g_events", metavar="COMMAND", required=True)
    c = g_events_commands.add_parser('get-events-home', parents=[common], help='Get the events page: current, upcoming, joined, and featured events.', description='Get the events page: current, upcoming, joined, and featured events.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events get-events-home']), formatter_class=RAW)
    c.set_defaults(handler=_run_events_get_events_home, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'events_get_events_home'})
    c = g_events_commands.add_parser('create-event', parents=[common], help='Create an event on a route.', description='Create an event on a route.', usage='%(prog)s --route-id ROUTE_ID --title TITLE --type {RACE,GROUP_RIDE} --accessibility {PUBLIC,PRIVATE,PROTECTED} --date-time-local DATE_TIME_LOCAL --date-time-offset DATE_TIME_OFFSET [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events create-event --route-id ROUTE_ID --title TITLE --type RACE --accessibility PUBLIC --date-time-local DATE_TIME_LOCAL --date-time-offset DATE_TIME_OFFSET', 'codapact-rouvy events create-event --route-id ROUTE_ID --title TITLE --type RACE --accessibility PUBLIC --date-time-local DATE_TIME_LOCAL --date-time-offset DATE_TIME_OFFSET --dry-run']), formatter_class=RAW)
    c.add_argument('--route-id', dest='p_route_id', metavar='ROUTE_ID', required=True)
    c.add_argument('--title', dest='p_title', metavar='TITLE', required=True)
    c.add_argument('--type', dest='p_type', choices=['RACE', 'GROUP_RIDE'], required=True)
    c.add_argument('--accessibility', dest='p_accessibility', choices=['PUBLIC', 'PRIVATE', 'PROTECTED'], required=True)
    c.add_argument('--date-time-local', dest='p_date_time_local', metavar='DATE_TIME_LOCAL', required=True, help='Local start, such as 2027-03-01T18:00.')
    c.add_argument('--date-time-offset', dest='p_date_time_offset', type=integer, metavar='DATE_TIME_OFFSET', required=True, help="The local time's offset from UTC, in minutes.")
    c.add_argument('--laps-count', dest='p_laps_count', type=integer, metavar='LAPS_COUNT')
    c.add_argument('--is-multilap', dest='p_is_multilap', action=argparse.BooleanOptionalAction)
    c.add_argument('--disable-drafting', dest='p_disable_drafting', action=argparse.BooleanOptionalAction)
    c.add_argument('--smart-trainers-only', dest='p_smart_trainers_only', action=argparse.BooleanOptionalAction)
    c.set_defaults(handler=_run_events_create_event, flags={'body.route_id': '--route-id', 'body.title': '--title', 'body.type': '--type', 'body.accessibility': '--accessibility', 'body.date_time_local': '--date-time-local', 'body.date_time_offset': '--date-time-offset', 'body.laps_count': '--laps-count', 'body.is_multilap': '--is-multilap', 'body.disable_drafting': '--disable-drafting', 'body.smart_trainers_only': '--smart-trainers-only'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'events_create_event'})
    c = g_events_commands.add_parser('search-events', parents=[common], help='Search events.', description='Search events.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events search-events']), formatter_class=RAW)
    c.add_argument('--search-query', dest='p_search_query', metavar='SEARCH_QUERY')
    c.add_argument('--non-drafting', dest='p_non_drafting', action=argparse.BooleanOptionalAction)
    c.add_argument('--official', dest='p_official', action=argparse.BooleanOptionalAction)
    c.add_argument('--smart-trainers-only', dest='p_smart_trainers_only', action=argparse.BooleanOptionalAction)
    c.add_argument('--joined', dest='p_joined', action=argparse.BooleanOptionalAction)
    c.add_argument('--date-range', dest='p_date_range', metavar='DATE_RANGE')
    c.add_argument('--date-from', dest='p_date_from', metavar='DATE_FROM')
    c.add_argument('--time-from', dest='p_time_from', metavar='TIME_FROM')
    c.add_argument('--date-to', dest='p_date_to', metavar='DATE_TO')
    c.add_argument('--time-to', dest='p_time_to', metavar='TIME_TO')
    c.add_argument('--created-by-friends-of', dest='p_created_by_friends_of', action=argparse.BooleanOptionalAction)
    c.add_argument('--created-by-self', dest='p_created_by_self', action=argparse.BooleanOptionalAction)
    c.add_argument('--created-by', dest='p_created_by', action="append", metavar='CREATED_BY')
    c.add_argument('--offset', dest='p_offset', type=integer, metavar='OFFSET', help='How many items to skip.')
    c.set_defaults(handler=_run_events_search_events, flags={'search_query': '--search-query', 'non_drafting': '--non-drafting', 'official': '--official', 'smart_trainers_only': '--smart-trainers-only', 'joined': '--joined', 'date_range': '--date-range', 'date_from': '--date-from', 'time_from': '--time-from', 'date_to': '--date-to', 'time_to': '--time-to', 'created_by_friends_of': '--created-by-friends-of', 'created_by_self': '--created-by-self', 'created_by': '--created-by', 'offset': '--offset'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'events_search_events'})
    c = g_events_commands.add_parser('get-event', parents=[common], help='Get one event.', description='Get one event.', usage='%(prog)s EVENT_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events get-event EVENT_ID']), formatter_class=RAW)
    c.add_argument('p_event_id', metavar='EVENT_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--event-id', dest='p_event_id', default=argparse.SUPPRESS, metavar='EVENT_ID', help='same as EVENT_ID')
    c.set_defaults(handler=_run_events_get_event, flags={'event_id': '--event-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'events_get_event'})
    c = g_events_commands.add_parser('get-leaderboard', parents=[common], help="Get an event's results.", description="Get an event's results.", usage='%(prog)s EVENT_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events get-leaderboard EVENT_ID']), formatter_class=RAW)
    c.add_argument('p_event_id', metavar='EVENT_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--event-id', dest='p_event_id', default=argparse.SUPPRESS, metavar='EVENT_ID', help='same as EVENT_ID')
    c.add_argument('--category', dest='p_category', choices=['MALE', 'FEMALE'], help='Only men or only women.')
    c.add_argument('--age-group', dest='p_age_group', choices=['17-29', '30-39', '40-49', '50-59', '60+'], help='Only riders of this age group.')
    c.add_argument('--friends-only', dest='p_friends_only', action=argparse.BooleanOptionalAction, help='Only riders who are your friends.')
    c.add_argument('--page', dest='p_page', type=integer, metavar='PAGE', help='Page number, from 1.')
    c.set_defaults(handler=_run_events_get_leaderboard, flags={'event_id': '--event-id', 'category': '--category', 'age_group': '--age-group', 'friends_only': '--friends-only', 'page': '--page'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'events_get_leaderboard'})
    c = g_events_commands.add_parser('list-registrations', parents=[common], help='List the riders registered for an event.', description='List the riders registered for an event.', usage='%(prog)s EVENT_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events list-registrations EVENT_ID']), formatter_class=RAW)
    c.add_argument('p_event_id', metavar='EVENT_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--event-id', dest='p_event_id', default=argparse.SUPPRESS, metavar='EVENT_ID', help='same as EVENT_ID')
    c.set_defaults(handler=_run_events_list_registrations, flags={'event_id': '--event-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'events_list_registrations'})
    c = g_events_commands.add_parser('get-event-rider-detail', parents=[common], help='Get your own state for an event.', description='Get your own state for an event.', usage='%(prog)s EVENT_SESSION_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events get-event-rider-detail EVENT_SESSION_ID']), formatter_class=RAW)
    c.add_argument('p_event_session_id', metavar='EVENT_SESSION_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--event-session-id', dest='p_event_session_id', default=argparse.SUPPRESS, metavar='EVENT_SESSION_ID', help='same as EVENT_SESSION_ID')
    c.set_defaults(handler=_run_events_get_event_rider_detail, flags={'event_session_id': '--event-session-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'events_get_event_rider_detail'})
    c = g_events_commands.add_parser('join-event', parents=[common], help='Register for an event.', description='Register for an event.', usage='%(prog)s EVENT_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events join-event EVENT_ID', 'codapact-rouvy events join-event EVENT_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_event_id', metavar='EVENT_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--event-id', dest='p_event_id', default=argparse.SUPPRESS, metavar='EVENT_ID', help='same as EVENT_ID')
    c.set_defaults(handler=_run_events_join_event, flags={'event_id': '--event-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'events_join_event'})
    c = g_events_commands.add_parser('leave-event', parents=[common], help='Withdraw from an event.', description='Withdraw from an event.', usage='%(prog)s EVENT_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events leave-event EVENT_ID --dry-run', 'codapact-rouvy events leave-event EVENT_ID --yes']), formatter_class=RAW)
    c.add_argument('p_event_id', metavar='EVENT_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--event-id', dest='p_event_id', default=argparse.SUPPRESS, metavar='EVENT_ID', help='same as EVENT_ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_events_leave_event, flags={'event_id': '--event-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'events_leave_event'})
    c = g_events_commands.add_parser('set-leader', parents=[common], help='Make a rider the leader of your event.', description='Make a rider the leader of your event.', usage='%(prog)s EVENT_ID --firebase-uid FIREBASE_UID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events set-leader EVENT_ID --firebase-uid FIREBASE_UID', 'codapact-rouvy events set-leader EVENT_ID --firebase-uid FIREBASE_UID --dry-run']), formatter_class=RAW)
    c.add_argument('p_event_id', metavar='EVENT_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--event-id', dest='p_event_id', default=argparse.SUPPRESS, metavar='EVENT_ID', help='same as EVENT_ID')
    c.add_argument('--firebase-uid', dest='p_firebase_uid', metavar='FIREBASE_UID', required=True, help="A rider's ID; your own when left out.")
    c.set_defaults(handler=_run_events_set_leader, flags={'event_id': '--event-id', 'body.firebase_uid': '--firebase-uid'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'events_set_leader'})
    c = g_events_commands.add_parser('get-event-options', parents=[common], help='Get the values the event editor accepts.', description='Get the values the event editor accepts.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events get-event-options']), formatter_class=RAW)
    c.add_argument('--route-id', dest='p_route_id', metavar='ROUTE_ID')
    c.set_defaults(handler=_run_events_get_event_options, flags={'route_id': '--route-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'events_get_event_options'})
    c = g_events_commands.add_parser('update-event', parents=[common], help='Replace the settings of an event you created.', description='Replace the settings of an event you created.', usage='%(prog)s SESSION_ID --route-id ROUTE_ID --title TITLE --type {RACE,GROUP_RIDE} --accessibility {PUBLIC,PRIVATE,PROTECTED} --date-time-local DATE_TIME_LOCAL --date-time-offset DATE_TIME_OFFSET [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events update-event SESSION_ID --route-id ROUTE_ID --title TITLE --type RACE --accessibility PUBLIC --date-time-local DATE_TIME_LOCAL --date-time-offset DATE_TIME_OFFSET', 'codapact-rouvy events update-event SESSION_ID --route-id ROUTE_ID --title TITLE --type RACE --accessibility PUBLIC --date-time-local DATE_TIME_LOCAL --date-time-offset DATE_TIME_OFFSET --dry-run']), formatter_class=RAW)
    c.add_argument('p_session_id', metavar='SESSION_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--session-id', dest='p_session_id', default=argparse.SUPPRESS, metavar='SESSION_ID', help='same as SESSION_ID')
    c.add_argument('--route-id', dest='p_route_id', metavar='ROUTE_ID', required=True)
    c.add_argument('--title', dest='p_title', metavar='TITLE', required=True)
    c.add_argument('--type', dest='p_type', choices=['RACE', 'GROUP_RIDE'], required=True)
    c.add_argument('--accessibility', dest='p_accessibility', choices=['PUBLIC', 'PRIVATE', 'PROTECTED'], required=True)
    c.add_argument('--date-time-local', dest='p_date_time_local', metavar='DATE_TIME_LOCAL', required=True, help='Local start, such as 2027-03-01T18:00.')
    c.add_argument('--date-time-offset', dest='p_date_time_offset', type=integer, metavar='DATE_TIME_OFFSET', required=True, help="The local time's offset from UTC, in minutes.")
    c.add_argument('--laps-count', dest='p_laps_count', type=integer, metavar='LAPS_COUNT')
    c.add_argument('--is-multilap', dest='p_is_multilap', action=argparse.BooleanOptionalAction)
    c.add_argument('--disable-drafting', dest='p_disable_drafting', action=argparse.BooleanOptionalAction)
    c.add_argument('--smart-trainers-only', dest='p_smart_trainers_only', action=argparse.BooleanOptionalAction)
    c.set_defaults(handler=_run_events_update_event, flags={'session_id': '--session-id', 'body.route_id': '--route-id', 'body.title': '--title', 'body.type': '--type', 'body.accessibility': '--accessibility', 'body.date_time_local': '--date-time-local', 'body.date_time_offset': '--date-time-offset', 'body.laps_count': '--laps-count', 'body.is_multilap': '--is-multilap', 'body.disable_drafting': '--disable-drafting', 'body.smart_trainers_only': '--smart-trainers-only'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'events_update_event'})
    c = g_events_commands.add_parser('delete-event', parents=[common], help='Delete an event you created. This cannot be undone.', description='Delete an event you created. This cannot be undone.', usage='%(prog)s SESSION_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events delete-event SESSION_ID --dry-run', 'codapact-rouvy events delete-event SESSION_ID --yes']), formatter_class=RAW)
    c.add_argument('p_session_id', metavar='SESSION_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--session-id', dest='p_session_id', default=argparse.SUPPRESS, metavar='SESSION_ID', help='same as SESSION_ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_events_delete_event, flags={'session_id': '--session-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'events_delete_event'})
    c = g_events_commands.add_parser('invite-rider', parents=[common], help='Invite a rider to your event.', description='Invite a rider to your event.', usage='%(prog)s SESSION_ID --uid UID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events invite-rider SESSION_ID --uid UID', 'codapact-rouvy events invite-rider SESSION_ID --uid UID --dry-run']), formatter_class=RAW)
    c.add_argument('p_session_id', metavar='SESSION_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--session-id', dest='p_session_id', default=argparse.SUPPRESS, metavar='SESSION_ID', help='same as SESSION_ID')
    c.add_argument('--uid', dest='p_uid', metavar='UID', required=True)
    c.set_defaults(handler=_run_events_invite_rider, flags={'session_id': '--session-id', 'body.uid': '--uid'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'events_invite_rider'})
    c = g_events_commands.add_parser('invite-all-friends', parents=[common], help='Invite all friends to your event.', description='Invite all friends to your event.', usage='%(prog)s SESSION_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events invite-all-friends SESSION_ID', 'codapact-rouvy events invite-all-friends SESSION_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_session_id', metavar='SESSION_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--session-id', dest='p_session_id', default=argparse.SUPPRESS, metavar='SESSION_ID', help='same as SESSION_ID')
    c.set_defaults(handler=_run_events_invite_all_friends, flags={'session_id': '--session-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'events_invite_all_friends'})
    c = g_events_commands.add_parser('share-with-club', parents=[common], help='Share your event with your club.', description='Share your event with your club.', usage='%(prog)s SESSION_ID --invite-members --post-to-feed [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events share-with-club SESSION_ID --invite-members --post-to-feed', 'codapact-rouvy events share-with-club SESSION_ID --invite-members --post-to-feed --dry-run']), formatter_class=RAW)
    c.add_argument('p_session_id', metavar='SESSION_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--session-id', dest='p_session_id', default=argparse.SUPPRESS, metavar='SESSION_ID', help='same as SESSION_ID')
    c.add_argument('--invite-members', dest='p_invite_members', action=argparse.BooleanOptionalAction, required=True)
    c.add_argument('--post-to-feed', dest='p_post_to_feed', action=argparse.BooleanOptionalAction, required=True)
    c.set_defaults(handler=_run_events_share_with_club, flags={'session_id': '--session-id', 'body.invite_members': '--invite-members', 'body.post_to_feed': '--post-to-feed'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'events_share_with_club'})
    c = g_events_commands.add_parser('accept-invitation', parents=[common], help='Accept an event invitation.', description='Accept an event invitation.', usage='%(prog)s INVITATION_ID --session-id SESSION_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events accept-invitation INVITATION_ID --session-id SESSION_ID', 'codapact-rouvy events accept-invitation INVITATION_ID --session-id SESSION_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_invitation_id', metavar='INVITATION_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--invitation-id', dest='p_invitation_id', default=argparse.SUPPRESS, metavar='INVITATION_ID', help='same as INVITATION_ID')
    c.add_argument('--session-id', dest='p_session_id', metavar='SESSION_ID', required=True)
    c.set_defaults(handler=_run_events_accept_invitation, flags={'invitation_id': '--invitation-id', 'body.session_id': '--session-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'events_accept_invitation'})
    c = g_events_commands.add_parser('decline-invitation', parents=[common], help='Decline an event invitation.', description='Decline an event invitation.', usage='%(prog)s INVITATION_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events decline-invitation INVITATION_ID', 'codapact-rouvy events decline-invitation INVITATION_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_invitation_id', metavar='INVITATION_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--invitation-id', dest='p_invitation_id', default=argparse.SUPPRESS, metavar='INVITATION_ID', help='same as INVITATION_ID')
    c.set_defaults(handler=_run_events_decline_invitation, flags={'invitation_id': '--invitation-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'events_decline_invitation'})
    c = g_events_commands.add_parser('download-activities', parents=[common], help='Download the activities of an event you organized.', description="Mapped from the site's code; its answer has not been observed.", usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy events download-activities ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_events_download_activities, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'events_download_activities'})
    g_friends = commands.add_parser('friends', help='accept-request, decline-request, get-friends, … (7 commands)', description="Run 'codapact-rouvy friends COMMAND --help' for a command's options and examples.")
    g_friends_commands = g_friends.add_subparsers(dest="g_friends", metavar="COMMAND", required=True)
    c = g_friends_commands.add_parser('get-friends', parents=[common], help='Get friends, friend requests, and event invitations.', description='Get friends, friend requests, and event invitations.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy friends get-friends']), formatter_class=RAW)
    c.set_defaults(handler=_run_friends_get_friends, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'friends_get_friends'})
    c = g_friends_commands.add_parser('list-friends', parents=[common], help='List friends, a page at a time.', description='List friends, a page at a time.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy friends list-friends']), formatter_class=RAW)
    c.add_argument('--offset', dest='p_offset', type=integer, metavar='OFFSET', help='How many items to skip.')
    c.set_defaults(handler=_run_friends_list_friends, flags={'offset': '--offset'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'friends_list_friends'})
    c = g_friends_commands.add_parser('search-users', parents=[common_query], help='Find riders by name (3 characters at least).', description='Find riders by name (3 characters at least).', usage='%(prog)s --query QUERY [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy friends search-users --query QUERY'], ('query',)), formatter_class=RAW)
    c.add_argument('--query', dest='p_query', metavar='QUERY', required=True)
    c.add_argument('--offset', dest='p_offset', type=integer, metavar='OFFSET', help='How many items to skip.')
    c.set_defaults(handler=_run_friends_search_users, flags={'query': '--query', 'offset': '--offset'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'friends_search_users', 'shadows': ['query']})
    c = g_friends_commands.add_parser('send-request', parents=[common], help='Send a friend request.', description='Send a friend request.', usage='%(prog)s FRIEND_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy friends send-request FRIEND_ID --username USERNAME', 'codapact-rouvy friends send-request FRIEND_ID --username USERNAME --dry-run']), formatter_class=RAW)
    c.add_argument('p_friend_id', metavar='FRIEND_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--friend-id', dest='p_friend_id', default=argparse.SUPPRESS, metavar='FRIEND_ID', help='same as FRIEND_ID')
    c.add_argument('--username', dest='p_username', metavar='USERNAME', help='4 to 25 letters, digits, dots, hyphens, or underscores.')
    c.set_defaults(handler=_run_friends_send_request, flags={'friend_id': '--friend-id', 'body.username': '--username'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'friends_send_request', 'requires_one_of': [['--username']]})
    c = g_friends_commands.add_parser('accept-request', parents=[common], help='Accept a friend request.', description='Accept a friend request.', usage='%(prog)s REQUEST_ID --friend-id FRIEND_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy friends accept-request REQUEST_ID --friend-id FRIEND_ID', 'codapact-rouvy friends accept-request REQUEST_ID --friend-id FRIEND_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_request_id', metavar='REQUEST_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--request-id', dest='p_request_id', default=argparse.SUPPRESS, metavar='REQUEST_ID', help='same as REQUEST_ID')
    c.add_argument('--friend-id', dest='p_friend_id', metavar='FRIEND_ID', required=True)
    c.set_defaults(handler=_run_friends_accept_request, flags={'request_id': '--request-id', 'body.friend_id': '--friend-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'friends_accept_request'})
    c = g_friends_commands.add_parser('decline-request', parents=[common], help='Decline a friend request.', description='Decline a friend request.', usage='%(prog)s REQUEST_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy friends decline-request REQUEST_ID', 'codapact-rouvy friends decline-request REQUEST_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_request_id', metavar='REQUEST_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--request-id', dest='p_request_id', default=argparse.SUPPRESS, metavar='REQUEST_ID', help='same as REQUEST_ID')
    c.set_defaults(handler=_run_friends_decline_request, flags={'request_id': '--request-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'friends_decline_request'})
    c = g_friends_commands.add_parser('remove-friend', parents=[common], help='Remove a friend.', description='Remove a friend.', usage='%(prog)s FRIEND_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy friends remove-friend FRIEND_ID --dry-run', 'codapact-rouvy friends remove-friend FRIEND_ID --yes']), formatter_class=RAW)
    c.add_argument('p_friend_id', metavar='FRIEND_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--friend-id', dest='p_friend_id', default=argparse.SUPPRESS, metavar='FRIEND_ID', help='same as FRIEND_ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_friends_remove_friend, flags={'friend_id': '--friend-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'friends_remove_friend'})
    g_groups = commands.add_parser('groups', help='accept-club-request, accept-community-request, accept-group-invitation, … (48 commands)', description="Run 'codapact-rouvy groups COMMAND --help' for a command's options and examples.")
    g_groups_commands = g_groups.add_subparsers(dest="g_groups", metavar="COMMAND", required=True)
    c = g_groups_commands.add_parser('get-social-home', parents=[common], help='Get your club and communities, and suggestions.', description='Get your club and communities, and suggestions.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups get-social-home']), formatter_class=RAW)
    c.set_defaults(handler=_run_groups_get_social_home, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_get_social_home'})
    c = g_groups_commands.add_parser('search-clubs', parents=[common], help='Search clubs.', description='Search clubs.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups search-clubs']), formatter_class=RAW)
    c.add_argument('--search', dest='p_search', metavar='SEARCH')
    c.add_argument('--offset', dest='p_offset', type=integer, metavar='OFFSET', help='How many items to skip.')
    c.set_defaults(handler=_run_groups_search_clubs, flags={'search': '--search', 'offset': '--offset'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_search_clubs'})
    c = g_groups_commands.add_parser('get-club', parents=[common], help='Get a club with its posts and permissions.', description='Get a club with its posts and permissions.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups get-club ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_groups_get_club, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_get_club'})
    c = g_groups_commands.add_parser('update-club', parents=[common], help="Replace a club's details.", description="Replace a club's details.", usage='%(prog)s ID --name NAME --tag TAG --description DESCRIPTION --access {open,approval_required,invite_only} [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups update-club ID --name NAME --tag TAG --description DESCRIPTION --access open', 'codapact-rouvy groups update-club ID --name NAME --tag TAG --description DESCRIPTION --access open --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--name', dest='p_name', metavar='NAME', required=True)
    c.add_argument('--tag', dest='p_tag', metavar='TAG', required=True)
    c.add_argument('--description', dest='p_description', metavar='DESCRIPTION', required=True)
    c.add_argument('--access', dest='p_access', choices=['open', 'approval_required', 'invite_only'], required=True)
    c.add_argument('--country', dest='p_country', metavar='COUNTRY', help='Two-letter country code.')
    c.add_argument('--recruiting', dest='p_recruiting', action=argparse.BooleanOptionalAction)
    c.add_argument('--focus', dest='p_focus', metavar='FOCUS')
    c.add_argument('--wkg', dest='p_wkg', metavar='WKG')
    c.add_argument('--riding-time', dest='p_riding_time', metavar='RIDING_TIME')
    c.set_defaults(handler=_run_groups_update_club, flags={'id': '--id', 'body.name': '--name', 'body.tag': '--tag', 'body.description': '--description', 'body.access': '--access', 'body.country': '--country', 'body.recruiting': '--recruiting', 'body.focus': '--focus', 'body.wkg': '--wkg', 'body.riding_time': '--riding-time'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_update_club'})
    c = g_groups_commands.add_parser('list-club-members', parents=[common], help="List a club's members and requests.", description="List a club's members and requests.", usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups list-club-members ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_groups_list_club_members, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_list_club_members'})
    c = g_groups_commands.add_parser('set-club-member-role', parents=[common], help="Change a club member's role.", description="Change a club member's role.", usage='%(prog)s ID USER_ID --role {ADMIN,MEMBER} [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups set-club-member-role ID USER_ID --role ADMIN', 'codapact-rouvy groups set-club-member-role ID USER_ID --role ADMIN --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_user_id', metavar='USER_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--user-id', dest='p_user_id', default=argparse.SUPPRESS, metavar='USER_ID', help='same as USER_ID')
    c.add_argument('--role', dest='p_role', choices=['ADMIN', 'MEMBER'], required=True)
    c.set_defaults(handler=_run_groups_set_club_member_role, flags={'id': '--id', 'user_id': '--user-id', 'body.role': '--role'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_set_club_member_role'})
    c = g_groups_commands.add_parser('remove-club-member', parents=[common], help='Remove a member from a club.', description='Remove a member from a club.', usage='%(prog)s ID USER_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups remove-club-member ID USER_ID --dry-run', 'codapact-rouvy groups remove-club-member ID USER_ID --yes']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_user_id', metavar='USER_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--user-id', dest='p_user_id', default=argparse.SUPPRESS, metavar='USER_ID', help='same as USER_ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_groups_remove_club_member, flags={'id': '--id', 'user_id': '--user-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'groups_remove_club_member'})
    c = g_groups_commands.add_parser('block-club-member', parents=[common], help='Remove a member from a club and keep them out.', description='Remove a member from a club and keep them out.', usage='%(prog)s ID USER_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups block-club-member ID USER_ID', 'codapact-rouvy groups block-club-member ID USER_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_user_id', metavar='USER_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--user-id', dest='p_user_id', default=argparse.SUPPRESS, metavar='USER_ID', help='same as USER_ID')
    c.set_defaults(handler=_run_groups_block_club_member, flags={'id': '--id', 'user_id': '--user-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_block_club_member'})
    c = g_groups_commands.add_parser('unblock-club-member', parents=[common], help='Let a blocked rider join a club again.', description='Let a blocked rider join a club again.', usage='%(prog)s ID USER_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups unblock-club-member ID USER_ID --dry-run', 'codapact-rouvy groups unblock-club-member ID USER_ID --yes']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_user_id', metavar='USER_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--user-id', dest='p_user_id', default=argparse.SUPPRESS, metavar='USER_ID', help='same as USER_ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_groups_unblock_club_member, flags={'id': '--id', 'user_id': '--user-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'groups_unblock_club_member'})
    c = g_groups_commands.add_parser('accept-club-request', parents=[common], help='Accept a request to join a club.', description='Accept a request to join a club.', usage='%(prog)s ID REQUEST_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups accept-club-request ID REQUEST_ID', 'codapact-rouvy groups accept-club-request ID REQUEST_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_request_id', metavar='REQUEST_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--request-id', dest='p_request_id', default=argparse.SUPPRESS, metavar='REQUEST_ID', help='same as REQUEST_ID')
    c.set_defaults(handler=_run_groups_accept_club_request, flags={'id': '--id', 'request_id': '--request-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_accept_club_request'})
    c = g_groups_commands.add_parser('decline-club-request', parents=[common], help='Decline a request to join a club.', description='Decline a request to join a club.', usage='%(prog)s ID REQUEST_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups decline-club-request ID REQUEST_ID', 'codapact-rouvy groups decline-club-request ID REQUEST_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_request_id', metavar='REQUEST_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--request-id', dest='p_request_id', default=argparse.SUPPRESS, metavar='REQUEST_ID', help='same as REQUEST_ID')
    c.set_defaults(handler=_run_groups_decline_club_request, flags={'id': '--id', 'request_id': '--request-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_decline_club_request'})
    c = g_groups_commands.add_parser('search-communities', parents=[common], help='Search communities.', description='Search communities.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups search-communities']), formatter_class=RAW)
    c.add_argument('--search', dest='p_search', metavar='SEARCH')
    c.add_argument('--offset', dest='p_offset', type=integer, metavar='OFFSET', help='How many items to skip.')
    c.set_defaults(handler=_run_groups_search_communities, flags={'search': '--search', 'offset': '--offset'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_search_communities'})
    c = g_groups_commands.add_parser('get-community', parents=[common], help='Get a community with its posts and permissions.', description='Get a community with its posts and permissions.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups get-community ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_groups_get_community, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_get_community'})
    c = g_groups_commands.add_parser('update-community', parents=[common], help="Replace a community's details.", description="Replace a community's details.", usage='%(prog)s ID --name NAME --description DESCRIPTION [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups update-community ID --name NAME --description DESCRIPTION', 'codapact-rouvy groups update-community ID --name NAME --description DESCRIPTION --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--name', dest='p_name', metavar='NAME', required=True)
    c.add_argument('--description', dest='p_description', metavar='DESCRIPTION', required=True)
    c.add_argument('--feed-settings', dest='p_feed_settings', metavar='FEED_SETTINGS')
    c.set_defaults(handler=_run_groups_update_community, flags={'id': '--id', 'body.name': '--name', 'body.description': '--description', 'body.feed_settings': '--feed-settings'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_update_community'})
    c = g_groups_commands.add_parser('list-community-members', parents=[common], help="List a community's members and requests.", description="List a community's members and requests.", usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups list-community-members ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_groups_list_community_members, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_list_community_members'})
    c = g_groups_commands.add_parser('set-community-member-role', parents=[common], help="Change a community member's role.", description="Change a community member's role.", usage='%(prog)s ID USER_ID --role {ADMIN,MEMBER} [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups set-community-member-role ID USER_ID --role ADMIN', 'codapact-rouvy groups set-community-member-role ID USER_ID --role ADMIN --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_user_id', metavar='USER_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--user-id', dest='p_user_id', default=argparse.SUPPRESS, metavar='USER_ID', help='same as USER_ID')
    c.add_argument('--role', dest='p_role', choices=['ADMIN', 'MEMBER'], required=True)
    c.set_defaults(handler=_run_groups_set_community_member_role, flags={'id': '--id', 'user_id': '--user-id', 'body.role': '--role'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_set_community_member_role'})
    c = g_groups_commands.add_parser('remove-community-member', parents=[common], help='Remove a member from a community.', description='Remove a member from a community.', usage='%(prog)s ID USER_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups remove-community-member ID USER_ID --dry-run', 'codapact-rouvy groups remove-community-member ID USER_ID --yes']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_user_id', metavar='USER_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--user-id', dest='p_user_id', default=argparse.SUPPRESS, metavar='USER_ID', help='same as USER_ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_groups_remove_community_member, flags={'id': '--id', 'user_id': '--user-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'groups_remove_community_member'})
    c = g_groups_commands.add_parser('block-community-member', parents=[common], help='Remove a member from a community and keep them out.', description='Remove a member from a community and keep them out.', usage='%(prog)s ID USER_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups block-community-member ID USER_ID', 'codapact-rouvy groups block-community-member ID USER_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_user_id', metavar='USER_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--user-id', dest='p_user_id', default=argparse.SUPPRESS, metavar='USER_ID', help='same as USER_ID')
    c.set_defaults(handler=_run_groups_block_community_member, flags={'id': '--id', 'user_id': '--user-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_block_community_member'})
    c = g_groups_commands.add_parser('unblock-community-member', parents=[common], help='Let a blocked rider join a community again.', description='Let a blocked rider join a community again.', usage='%(prog)s ID USER_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups unblock-community-member ID USER_ID --dry-run', 'codapact-rouvy groups unblock-community-member ID USER_ID --yes']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_user_id', metavar='USER_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--user-id', dest='p_user_id', default=argparse.SUPPRESS, metavar='USER_ID', help='same as USER_ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_groups_unblock_community_member, flags={'id': '--id', 'user_id': '--user-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'groups_unblock_community_member'})
    c = g_groups_commands.add_parser('accept-community-request', parents=[common], help='Accept a request to join a community.', description='Accept a request to join a community.', usage='%(prog)s ID REQUEST_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups accept-community-request ID REQUEST_ID', 'codapact-rouvy groups accept-community-request ID REQUEST_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_request_id', metavar='REQUEST_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--request-id', dest='p_request_id', default=argparse.SUPPRESS, metavar='REQUEST_ID', help='same as REQUEST_ID')
    c.set_defaults(handler=_run_groups_accept_community_request, flags={'id': '--id', 'request_id': '--request-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_accept_community_request'})
    c = g_groups_commands.add_parser('decline-community-request', parents=[common], help='Decline a request to join a community.', description='Decline a request to join a community.', usage='%(prog)s ID REQUEST_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups decline-community-request ID REQUEST_ID', 'codapact-rouvy groups decline-community-request ID REQUEST_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_request_id', metavar='REQUEST_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--request-id', dest='p_request_id', default=argparse.SUPPRESS, metavar='REQUEST_ID', help='same as REQUEST_ID')
    c.set_defaults(handler=_run_groups_decline_community_request, flags={'id': '--id', 'request_id': '--request-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_decline_community_request'})
    c = g_groups_commands.add_parser('get-club-leaderboard', parents=[common], help="Get a club's member leaderboard.", description="Get a club's member leaderboard.", usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups get-club-leaderboard ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_groups_get_club_leaderboard, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_get_club_leaderboard'})
    c = g_groups_commands.add_parser('set-club-logo', parents=[common], help="Replace a club's logo.", description="Replace a club's logo.", usage='%(prog)s ID --image IMAGE [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups set-club-logo ID --image IMAGE', 'codapact-rouvy groups set-club-logo ID --image IMAGE --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--image', dest='p_image', type=binary_value, metavar='IMAGE', required=True, help='A picture. On the command line: @PATH.')
    c.set_defaults(handler=_run_groups_set_club_logo, flags={'id': '--id', 'body.image': '--image'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_set_club_logo'})
    c = g_groups_commands.add_parser('remove-club-logo', parents=[common], help="Remove a club's logo.", description="Remove a club's logo.", usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups remove-club-logo ID --dry-run', 'codapact-rouvy groups remove-club-logo ID --yes']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_groups_remove_club_logo, flags={'id': '--id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'groups_remove_club_logo'})
    c = g_groups_commands.add_parser('set-community-logo', parents=[common], help="Replace a community's logo.", description="Replace a community's logo.", usage='%(prog)s ID --logo LOGO [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups set-community-logo ID --logo LOGO', 'codapact-rouvy groups set-community-logo ID --logo LOGO --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--logo', dest='p_logo', type=binary_value, metavar='LOGO', required=True, help='A picture. On the command line: @PATH.')
    c.set_defaults(handler=_run_groups_set_community_logo, flags={'id': '--id', 'body.logo': '--logo'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_set_community_logo'})
    c = g_groups_commands.add_parser('remove-community-logo', parents=[common], help="Remove a community's logo.", description="Remove a community's logo.", usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups remove-community-logo ID --dry-run', 'codapact-rouvy groups remove-community-logo ID --yes']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_groups_remove_community_logo, flags={'id': '--id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'groups_remove_community_logo'})
    c = g_groups_commands.add_parser('set-community-cover', parents=[common], help="Replace a community's cover picture.", description="Replace a community's cover picture.", usage='%(prog)s ID --cover-image COVER_IMAGE [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups set-community-cover ID --cover-image COVER_IMAGE', 'codapact-rouvy groups set-community-cover ID --cover-image COVER_IMAGE --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--cover-image', dest='p_cover_image', type=binary_value, metavar='COVER_IMAGE', required=True, help='A picture. On the command line: @PATH.')
    c.set_defaults(handler=_run_groups_set_community_cover, flags={'id': '--id', 'body.cover_image': '--cover-image'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_set_community_cover'})
    c = g_groups_commands.add_parser('remove-community-cover', parents=[common], help="Remove a community's cover picture.", description="Remove a community's cover picture.", usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups remove-community-cover ID --dry-run', 'codapact-rouvy groups remove-community-cover ID --yes']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_groups_remove_community_cover, flags={'id': '--id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'groups_remove_community_cover'})
    c = g_groups_commands.add_parser('get-club-draft', parents=[common], help='Get the saved draft of a new club.', description='Get the saved draft of a new club.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups get-club-draft']), formatter_class=RAW)
    c.set_defaults(handler=_run_groups_get_club_draft, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_get_club_draft'})
    c = g_groups_commands.add_parser('save-club-draft', parents=[common], help='Save the details of a new club. Nothing is created yet.', description='Save the details of a new club. Nothing is created yet.', usage='%(prog)s --name NAME --tag TAG --description DESCRIPTION --access {open,approval_required,invite_only} [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups save-club-draft --name NAME --tag TAG --description DESCRIPTION --access open', 'codapact-rouvy groups save-club-draft --name NAME --tag TAG --description DESCRIPTION --access open --dry-run']), formatter_class=RAW)
    c.add_argument('--name', dest='p_name', metavar='NAME', required=True)
    c.add_argument('--tag', dest='p_tag', metavar='TAG', required=True)
    c.add_argument('--description', dest='p_description', metavar='DESCRIPTION', required=True)
    c.add_argument('--access', dest='p_access', choices=['open', 'approval_required', 'invite_only'], required=True)
    c.add_argument('--country', dest='p_country', metavar='COUNTRY', help='Two-letter country code.')
    c.add_argument('--recruiting', dest='p_recruiting', action=argparse.BooleanOptionalAction)
    c.add_argument('--focus', dest='p_focus', metavar='FOCUS')
    c.add_argument('--wkg', dest='p_wkg', metavar='WKG')
    c.add_argument('--riding-time', dest='p_riding_time', metavar='RIDING_TIME')
    c.set_defaults(handler=_run_groups_save_club_draft, flags={'body.name': '--name', 'body.tag': '--tag', 'body.description': '--description', 'body.access': '--access', 'body.country': '--country', 'body.recruiting': '--recruiting', 'body.focus': '--focus', 'body.wkg': '--wkg', 'body.riding_time': '--riding-time'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_save_club_draft'})
    c = g_groups_commands.add_parser('create-club', parents=[common], help='Create the club from its draft. This spends coins.', description='Create the club from its draft. This spends coins.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups create-club --force FORCE', 'codapact-rouvy groups create-club --force FORCE --dry-run']), formatter_class=RAW)
    c.add_argument('--force', dest='p_force', action=argparse.BooleanOptionalAction)
    c.set_defaults(handler=_run_groups_create_club, flags={'body.force': '--force'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_create_club', 'requires_one_of': [['--force']]})
    c = g_groups_commands.add_parser('get-community-draft', parents=[common], help='Get the saved draft of a new community.', description='Get the saved draft of a new community.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups get-community-draft']), formatter_class=RAW)
    c.set_defaults(handler=_run_groups_get_community_draft, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_get_community_draft'})
    c = g_groups_commands.add_parser('save-community-draft', parents=[common], help='Save the details of a new community. Nothing is created yet.', description='Save the details of a new community. Nothing is created yet.', usage='%(prog)s --name NAME --description DESCRIPTION [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups save-community-draft --name NAME --description DESCRIPTION', 'codapact-rouvy groups save-community-draft --name NAME --description DESCRIPTION --dry-run']), formatter_class=RAW)
    c.add_argument('--name', dest='p_name', metavar='NAME', required=True)
    c.add_argument('--description', dest='p_description', metavar='DESCRIPTION', required=True)
    c.add_argument('--feed-settings', dest='p_feed_settings', metavar='FEED_SETTINGS')
    c.set_defaults(handler=_run_groups_save_community_draft, flags={'body.name': '--name', 'body.description': '--description', 'body.feed_settings': '--feed-settings'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_save_community_draft'})
    c = g_groups_commands.add_parser('create-community', parents=[common], help='Create the community from its draft. This spends coins.', description='Create the community from its draft. This spends coins.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups create-community', 'codapact-rouvy groups create-community --dry-run']), formatter_class=RAW)
    c.set_defaults(handler=_run_groups_create_community, flags={}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_create_community'})
    c = g_groups_commands.add_parser('get-membership-conflict', parents=[common], help='Check whether a club membership stops you from joining another club.', description='Check whether a club membership stops you from joining another club.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups get-membership-conflict']), formatter_class=RAW)
    c.set_defaults(handler=_run_groups_get_membership_conflict, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_get_membership_conflict'})
    c = g_groups_commands.add_parser('join-group', parents=[common], help='Join an open club or community. `forceJoin` leaves your current club first.', description='Join an open club or community. `forceJoin` leaves your current club first.', usage='%(prog)s GROUP_ID --group-type {CLUB,COMMUNITY} [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups join-group GROUP_ID --group-type CLUB', 'codapact-rouvy groups join-group GROUP_ID --group-type CLUB --dry-run']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--group-type', dest='p_group_type', choices=['CLUB', 'COMMUNITY'], required=True)
    c.add_argument('--force-join', dest='p_force_join', action=argparse.BooleanOptionalAction)
    c.set_defaults(handler=_run_groups_join_group, flags={'group_id': '--group-id', 'body.group_type': '--group-type', 'body.force_join': '--force-join'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_join_group'})
    c = g_groups_commands.add_parser('request-membership', parents=[common], help='Ask to join a club or community.', description='Ask to join a club or community.', usage='%(prog)s GROUP_ID --group-type {CLUB,COMMUNITY} [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups request-membership GROUP_ID --group-type CLUB', 'codapact-rouvy groups request-membership GROUP_ID --group-type CLUB --dry-run']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--group-type', dest='p_group_type', choices=['CLUB', 'COMMUNITY'], required=True)
    c.add_argument('--force-join', dest='p_force_join', action=argparse.BooleanOptionalAction)
    c.set_defaults(handler=_run_groups_request_membership, flags={'group_id': '--group-id', 'body.group_type': '--group-type', 'body.force_join': '--force-join'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_request_membership'})
    c = g_groups_commands.add_parser('cancel-membership-request', parents=[common], help='Cancel your request to join.', description='Cancel your request to join.', usage='%(prog)s GROUP_ID --group-type {CLUB,COMMUNITY} [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups cancel-membership-request GROUP_ID --group-type CLUB', 'codapact-rouvy groups cancel-membership-request GROUP_ID --group-type CLUB --dry-run']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--group-type', dest='p_group_type', choices=['CLUB', 'COMMUNITY'], required=True)
    c.add_argument('--request-id', dest='p_request_id', metavar='REQUEST_ID')
    c.set_defaults(handler=_run_groups_cancel_membership_request, flags={'group_id': '--group-id', 'body.group_type': '--group-type', 'body.request_id': '--request-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_cancel_membership_request'})
    c = g_groups_commands.add_parser('accept-group-invitation', parents=[common], help='Accept an invitation to a club or community.', description='Accept an invitation to a club or community.', usage='%(prog)s GROUP_ID --group-type {CLUB,COMMUNITY} --request-id REQUEST_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups accept-group-invitation GROUP_ID --group-type CLUB --request-id REQUEST_ID', 'codapact-rouvy groups accept-group-invitation GROUP_ID --group-type CLUB --request-id REQUEST_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--group-type', dest='p_group_type', choices=['CLUB', 'COMMUNITY'], required=True)
    c.add_argument('--request-id', dest='p_request_id', metavar='REQUEST_ID', required=True)
    c.add_argument('--force-join', dest='p_force_join', action=argparse.BooleanOptionalAction)
    c.set_defaults(handler=_run_groups_accept_group_invitation, flags={'group_id': '--group-id', 'body.group_type': '--group-type', 'body.request_id': '--request-id', 'body.force_join': '--force-join'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_accept_group_invitation'})
    c = g_groups_commands.add_parser('decline-group-invitation', parents=[common], help='Decline an invitation to a club or community.', description='Decline an invitation to a club or community.', usage='%(prog)s GROUP_ID --group-type {CLUB,COMMUNITY} --request-id REQUEST_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups decline-group-invitation GROUP_ID --group-type CLUB --request-id REQUEST_ID', 'codapact-rouvy groups decline-group-invitation GROUP_ID --group-type CLUB --request-id REQUEST_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--group-type', dest='p_group_type', choices=['CLUB', 'COMMUNITY'], required=True)
    c.add_argument('--request-id', dest='p_request_id', metavar='REQUEST_ID', required=True)
    c.set_defaults(handler=_run_groups_decline_group_invitation, flags={'group_id': '--group-id', 'body.group_type': '--group-type', 'body.request_id': '--request-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_decline_group_invitation'})
    c = g_groups_commands.add_parser('leave-group', parents=[common], help='Leave a club or community.', description='Leave a club or community.', usage='%(prog)s GROUP_ID --group-type {CLUB,COMMUNITY} [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups leave-group GROUP_ID --group-type CLUB', 'codapact-rouvy groups leave-group GROUP_ID --group-type CLUB --dry-run']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--group-type', dest='p_group_type', choices=['CLUB', 'COMMUNITY'], required=True)
    c.set_defaults(handler=_run_groups_leave_group, flags={'group_id': '--group-id', 'body.group_type': '--group-type'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_leave_group'})
    c = g_groups_commands.add_parser('respond-to-join-request', parents=[common], help='Answer a join request from a notification.', description='Answer a join request from a notification.', usage='%(prog)s GROUP_ID REQUEST_ID --intent {accept-join-request,decline-join-request} [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups respond-to-join-request GROUP_ID REQUEST_ID --intent accept-join-request', 'codapact-rouvy groups respond-to-join-request GROUP_ID REQUEST_ID --intent accept-join-request --dry-run']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_request_id', metavar='REQUEST_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--request-id', dest='p_request_id', default=argparse.SUPPRESS, metavar='REQUEST_ID', help='same as REQUEST_ID')
    c.add_argument('--intent', dest='p_intent', choices=['accept-join-request', 'decline-join-request'], required=True)
    c.add_argument('--notification-id', dest='p_notification_id', metavar='NOTIFICATION_ID')
    c.set_defaults(handler=_run_groups_respond_to_join_request, flags={'group_id': '--group-id', 'request_id': '--request-id', 'body.intent': '--intent', 'body.notification_id': '--notification-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_respond_to_join_request'})
    c = g_groups_commands.add_parser('invite-to-group', parents=[common], help='Invite a rider to a club or community.', description='Invite a rider to a club or community.', usage='%(prog)s GROUP_ID USER_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups invite-to-group GROUP_ID USER_ID', 'codapact-rouvy groups invite-to-group GROUP_ID USER_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_user_id', metavar='USER_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--user-id', dest='p_user_id', default=argparse.SUPPRESS, metavar='USER_ID', help='same as USER_ID')
    c.set_defaults(handler=_run_groups_invite_to_group, flags={'group_id': '--group-id', 'user_id': '--user-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_invite_to_group'})
    c = g_groups_commands.add_parser('share-group', parents=[common], help='Share a club or community with a rider.', description='Share a club or community with a rider.', usage='%(prog)s GROUP_ID USER_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups share-group GROUP_ID USER_ID', 'codapact-rouvy groups share-group GROUP_ID USER_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_user_id', metavar='USER_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--user-id', dest='p_user_id', default=argparse.SUPPRESS, metavar='USER_ID', help='same as USER_ID')
    c.set_defaults(handler=_run_groups_share_group, flags={'group_id': '--group-id', 'user_id': '--user-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_share_group'})
    c = g_groups_commands.add_parser('transfer-ownership', parents=[common], help='Make another member the owner.', description='Make another member the owner.', usage='%(prog)s GROUP_ID --new-owner-id NEW_OWNER_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups transfer-ownership GROUP_ID --new-owner-id NEW_OWNER_ID', 'codapact-rouvy groups transfer-ownership GROUP_ID --new-owner-id NEW_OWNER_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--new-owner-id', dest='p_new_owner_id', metavar='NEW_OWNER_ID', required=True)
    c.add_argument('--redirect-to', dest='p_redirect_to', metavar='REDIRECT_TO')
    c.set_defaults(handler=_run_groups_transfer_ownership, flags={'group_id': '--group-id', 'body.new_owner_id': '--new-owner-id', 'body.redirect_to': '--redirect-to'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_transfer_ownership'})
    c = g_groups_commands.add_parser('delete-group', parents=[common], help='Delete a club or community. This cannot be undone.', description='Delete a club or community. This cannot be undone.', usage='%(prog)s GROUP_ID --group-type {CLUB,COMMUNITY} [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups delete-group GROUP_ID --group-type CLUB --dry-run', 'codapact-rouvy groups delete-group GROUP_ID --group-type CLUB --yes']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--group-type', dest='p_group_type', choices=['CLUB', 'COMMUNITY'], required=True)
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_groups_delete_group, flags={'group_id': '--group-id', 'group_type': '--group-type'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'groups_delete_group'})
    c = g_groups_commands.add_parser('report-group', parents=[common], help='Report a club or community to ROUVY.', description='Report a club or community to ROUVY.', usage='%(prog)s GROUP_ID --reason REASON [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups report-group GROUP_ID --reason REASON', 'codapact-rouvy groups report-group GROUP_ID --reason REASON --dry-run']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--reason', dest='p_reason', metavar='REASON', required=True)
    c.set_defaults(handler=_run_groups_report_group, flags={'group_id': '--group-id', 'body.reason': '--reason'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_report_group'})
    c = g_groups_commands.add_parser('search-members', parents=[common_query], help='Find members who can become the owner.', description='Find members who can become the owner.', usage='%(prog)s GROUP_ID --query QUERY [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy groups search-members GROUP_ID --query QUERY'], ('query',)), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--query', dest='p_query', metavar='QUERY', required=True)
    c.add_argument('--offset', dest='p_offset', type=integer, metavar='OFFSET', help='How many items to skip.')
    c.set_defaults(handler=_run_groups_search_members, flags={'group_id': '--group-id', 'query': '--query', 'offset': '--offset'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'groups_search_members', 'shadows': ['query']})
    g_posts = commands.add_parser('posts', help='create-comment, create-post, delete-comment, … (9 commands)', description="Run 'codapact-rouvy posts COMMAND --help' for a command's options and examples.")
    g_posts_commands = g_posts.add_subparsers(dest="g_posts", metavar="COMMAND", required=True)
    c = g_posts_commands.add_parser('list-comments', parents=[common], help="List a post's comments.", description="List a post's comments.", usage='%(prog)s GROUP_ID POST_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy posts list-comments GROUP_ID POST_ID']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_post_id', metavar='POST_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--post-id', dest='p_post_id', default=argparse.SUPPRESS, metavar='POST_ID', help='same as POST_ID')
    c.add_argument('--after', dest='p_after', metavar='AFTER', help='The `cursors.next` of the previous page.')
    c.set_defaults(handler=_run_posts_list_comments, flags={'group_id': '--group-id', 'post_id': '--post-id', 'after': '--after'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'posts_list_comments'})
    c = g_posts_commands.add_parser('create-comment', parents=[common], help='Comment on a post.', description='Comment on a post.', usage='%(prog)s GROUP_ID POST_ID --content CONTENT [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy posts create-comment GROUP_ID POST_ID --content CONTENT', 'codapact-rouvy posts create-comment GROUP_ID POST_ID --content CONTENT --dry-run']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_post_id', metavar='POST_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--post-id', dest='p_post_id', default=argparse.SUPPRESS, metavar='POST_ID', help='same as POST_ID')
    c.add_argument('--content', dest='p_content', metavar='CONTENT', required=True)
    c.set_defaults(handler=_run_posts_create_comment, flags={'group_id': '--group-id', 'post_id': '--post-id', 'body.content': '--content'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'posts_create_comment'})
    c = g_posts_commands.add_parser('create-post', parents=[common], help='Post a message to a club or community.', description='Post a message to a club or community.', usage='%(prog)s GROUP_ID --content CONTENT [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy posts create-post GROUP_ID --content CONTENT', 'codapact-rouvy posts create-post GROUP_ID --content CONTENT --dry-run']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--content', dest='p_content', metavar='CONTENT', required=True)
    c.set_defaults(handler=_run_posts_create_post, flags={'group_id': '--group-id', 'body.content': '--content'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'posts_create_post'})
    c = g_posts_commands.add_parser('delete-post', parents=[common], help='Delete a post. This cannot be undone.', description='Delete a post. This cannot be undone.', usage='%(prog)s GROUP_ID POST_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy posts delete-post GROUP_ID POST_ID --dry-run', 'codapact-rouvy posts delete-post GROUP_ID POST_ID --yes']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_post_id', metavar='POST_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--post-id', dest='p_post_id', default=argparse.SUPPRESS, metavar='POST_ID', help='same as POST_ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_posts_delete_post, flags={'group_id': '--group-id', 'post_id': '--post-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'posts_delete_post'})
    c = g_posts_commands.add_parser('delete-comment', parents=[common], help='Delete a comment. This cannot be undone.', description='Delete a comment. This cannot be undone.', usage='%(prog)s GROUP_ID POST_ID COMMENT_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy posts delete-comment GROUP_ID POST_ID COMMENT_ID --dry-run', 'codapact-rouvy posts delete-comment GROUP_ID POST_ID COMMENT_ID --yes']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_post_id', metavar='POST_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_comment_id', metavar='COMMENT_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--post-id', dest='p_post_id', default=argparse.SUPPRESS, metavar='POST_ID', help='same as POST_ID')
    c.add_argument('--comment-id', dest='p_comment_id', default=argparse.SUPPRESS, metavar='COMMENT_ID', help='same as COMMENT_ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_posts_delete_comment, flags={'group_id': '--group-id', 'post_id': '--post-id', 'comment_id': '--comment-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'posts_delete_comment'})
    c = g_posts_commands.add_parser('pin-post', parents=[common], help='Pin a post.', description='Pin a post.', usage='%(prog)s GROUP_ID POST_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy posts pin-post GROUP_ID POST_ID', 'codapact-rouvy posts pin-post GROUP_ID POST_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_post_id', metavar='POST_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--post-id', dest='p_post_id', default=argparse.SUPPRESS, metavar='POST_ID', help='same as POST_ID')
    c.set_defaults(handler=_run_posts_pin_post, flags={'group_id': '--group-id', 'post_id': '--post-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'posts_pin_post'})
    c = g_posts_commands.add_parser('unpin-post', parents=[common], help='Unpin a post.', description='Unpin a post.', usage='%(prog)s GROUP_ID POST_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy posts unpin-post GROUP_ID POST_ID --dry-run', 'codapact-rouvy posts unpin-post GROUP_ID POST_ID --yes']), formatter_class=RAW)
    c.add_argument('p_group_id', metavar='GROUP_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_post_id', metavar='POST_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--group-id', dest='p_group_id', default=argparse.SUPPRESS, metavar='GROUP_ID', help='same as GROUP_ID')
    c.add_argument('--post-id', dest='p_post_id', default=argparse.SUPPRESS, metavar='POST_ID', help='same as POST_ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_posts_unpin_post, flags={'group_id': '--group-id', 'post_id': '--post-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'posts_unpin_post'})
    c = g_posts_commands.add_parser('report-post', parents=[common], help='Report a post to ROUVY.', description='Report a post to ROUVY.', usage='%(prog)s POST_ID --reason REASON [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy posts report-post POST_ID --reason REASON', 'codapact-rouvy posts report-post POST_ID --reason REASON --dry-run']), formatter_class=RAW)
    c.add_argument('p_post_id', metavar='POST_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--post-id', dest='p_post_id', default=argparse.SUPPRESS, metavar='POST_ID', help='same as POST_ID')
    c.add_argument('--reason', dest='p_reason', metavar='REASON', required=True)
    c.set_defaults(handler=_run_posts_report_post, flags={'post_id': '--post-id', 'body.reason': '--reason'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'posts_report_post'})
    c = g_posts_commands.add_parser('report-comment', parents=[common], help='Report a comment to ROUVY.', description='Report a comment to ROUVY.', usage='%(prog)s COMMENT_ID --reason REASON [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy posts report-comment COMMENT_ID --reason REASON', 'codapact-rouvy posts report-comment COMMENT_ID --reason REASON --dry-run']), formatter_class=RAW)
    c.add_argument('p_comment_id', metavar='COMMENT_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--comment-id', dest='p_comment_id', default=argparse.SUPPRESS, metavar='COMMENT_ID', help='same as COMMENT_ID')
    c.add_argument('--reason', dest='p_reason', metavar='REASON', required=True)
    c.set_defaults(handler=_run_posts_report_comment, flags={'comment_id': '--comment-id', 'body.reason': '--reason'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'posts_report_comment'})
    g_profile = commands.add_parser('profile', help='get-achievements, get-career, get-overview, … (9 commands)', description="Run 'codapact-rouvy profile COMMAND --help' for a command's options and examples.")
    g_profile_commands = g_profile.add_subparsers(dest="g_profile", metavar="COMMAND", required=True)
    c = g_profile_commands.add_parser('get-overview', parents=[common], help='Get your profile, career level, friend count, period totals, and recent activities.', description='Get your profile, career level, friend count, period totals, and recent\nactivities.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy profile get-overview']), formatter_class=RAW)
    c.set_defaults(handler=_run_profile_get_overview, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'profile_get_overview'})
    c = g_profile_commands.add_parser('get-career', parents=[common], help='Get your career level, experience, and coins.', description='Get your career level, experience, and coins.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy profile get-career']), formatter_class=RAW)
    c.set_defaults(handler=_run_profile_get_career, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'profile_get_career'})
    c = g_profile_commands.add_parser('get-achievements', parents=[common], help='Get your achievements and progress towards them.', description='Get your achievements and progress towards them.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy profile get-achievements']), formatter_class=RAW)
    c.set_defaults(handler=_run_profile_get_achievements, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'profile_get_achievements'})
    c = g_profile_commands.add_parser('get-trophies', parents=[common], help='Get your trophies from segments and routes.', description='Get your trophies from segments and routes.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy profile get-trophies']), formatter_class=RAW)
    c.set_defaults(handler=_run_profile_get_trophies, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'profile_get_trophies'})
    c = g_profile_commands.add_parser('get-social', parents=[common], help='Get your club, communities, and friends.', description='Get your club, communities, and friends.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy profile get-social']), formatter_class=RAW)
    c.set_defaults(handler=_run_profile_get_social, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'profile_get_social'})
    c = g_profile_commands.add_parser('get-rider-overview', parents=[common], help="Get another rider's profile, career level, period totals, and recent activities, as far as their privacy settings allow.", description="Get another rider's profile, career level, period totals, and recent\nactivities, as far as their privacy settings allow.", usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy profile get-rider-overview ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_profile_get_rider_overview, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'profile_get_rider_overview'})
    c = g_profile_commands.add_parser('get-rider-social', parents=[common], help="Get another rider's club, communities, and friends, as far as their privacy settings allow.", description="Get another rider's club, communities, and friends, as far as their privacy\nsettings allow.", usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy profile get-rider-social ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_profile_get_rider_social, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'profile_get_rider_social'})
    c = g_profile_commands.add_parser('list-trophies', parents=[common], help='List trophies, a page at a time.', description='List trophies, a page at a time.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy profile list-trophies']), formatter_class=RAW)
    c.add_argument('--page', dest='p_page', type=integer, metavar='PAGE', help='Page number, from 1.')
    c.set_defaults(handler=_run_profile_list_trophies, flags={'page': '--page'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'profile_list_trophies'})
    c = g_profile_commands.add_parser('get-year-in-review', parents=[common], help='Get the year-in-review statistics.', description='Get the year-in-review statistics.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy profile get-year-in-review']), formatter_class=RAW)
    c.set_defaults(handler=_run_profile_get_year_in_review, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'profile_get_year_in_review'})
    g_rewards = commands.add_parser('rewards', help='get-offer, redeem-offer', description="Run 'codapact-rouvy rewards COMMAND --help' for a command's options and examples.")
    g_rewards_commands = g_rewards.add_subparsers(dest="g_rewards", metavar="COMMAND", required=True)
    c = g_rewards_commands.add_parser('get-offer', parents=[common], help='Get a reward offer and its price in coins.', description="Mapped from the site's code; its answer has not been observed.", usage='%(prog)s CAMPAIGN_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy rewards get-offer CAMPAIGN_ID']), formatter_class=RAW)
    c.add_argument('p_campaign_id', metavar='CAMPAIGN_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--campaign-id', dest='p_campaign_id', default=argparse.SUPPRESS, metavar='CAMPAIGN_ID', help='same as CAMPAIGN_ID')
    c.set_defaults(handler=_run_rewards_get_offer, flags={'campaign_id': '--campaign-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'rewards_get_offer'})
    c = g_rewards_commands.add_parser('redeem-offer', parents=[common], help='Buy a reward. This spends coins.', description='Buy a reward. This spends coins.', usage='%(prog)s CAMPAIGN_ID --price PRICE [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy rewards redeem-offer CAMPAIGN_ID --price PRICE', 'codapact-rouvy rewards redeem-offer CAMPAIGN_ID --price PRICE --dry-run']), formatter_class=RAW)
    c.add_argument('p_campaign_id', metavar='CAMPAIGN_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--campaign-id', dest='p_campaign_id', default=argparse.SUPPRESS, metavar='CAMPAIGN_ID', help='same as CAMPAIGN_ID')
    c.add_argument('--price', dest='p_price', type=number, metavar='PRICE', required=True, help='The price in coins that the offer shows.')
    c.set_defaults(handler=_run_rewards_redeem_offer, flags={'campaign_id': '--campaign-id', 'body.price': '--price'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'rewards_redeem_offer'})
    g_routes = commands.add_parser('routes', help='add-to-collection, get-collection, get-geometries, … (18 commands)', description="Run 'codapact-rouvy routes COMMAND --help' for a command's options and examples.")
    g_routes_commands = g_routes.add_subparsers(dest="g_routes", metavar="COMMAND", required=True)
    c = g_routes_commands.add_parser('get-routes-home', parents=[common], help='Get the routes page: recommended, latest, and featured routes, and collections.', description='Get the routes page: recommended, latest, and featured routes, and\ncollections.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes get-routes-home']), formatter_class=RAW)
    c.set_defaults(handler=_run_routes_get_routes_home, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'routes_get_routes_home'})
    c = g_routes_commands.add_parser('search-routes', parents=[common], help="Search routes. Distances and elevations use the account's units.", description="Search routes. Distances and elevations use the account's units.", usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes search-routes']), formatter_class=RAW)
    c.add_argument('--search-query', dest='p_search_query', metavar='SEARCH_QUERY')
    c.add_argument('--min-distance', dest='p_min_distance', type=number, metavar='MIN_DISTANCE')
    c.add_argument('--max-distance', dest='p_max_distance', type=number, metavar='MAX_DISTANCE')
    c.add_argument('--min-elevation', dest='p_min_elevation', type=number, metavar='MIN_ELEVATION')
    c.add_argument('--max-elevation', dest='p_max_elevation', type=number, metavar='MAX_ELEVATION')
    c.add_argument('--min-avg-slope', dest='p_min_avg_slope', type=number, metavar='MIN_AVG_SLOPE')
    c.add_argument('--max-avg-slope', dest='p_max_avg_slope', type=number, metavar='MAX_AVG_SLOPE')
    c.add_argument('--min-max-slope', dest='p_min_max_slope', type=number, metavar='MIN_MAX_SLOPE')
    c.add_argument('--max-max-slope', dest='p_max_max_slope', type=number, metavar='MAX_MAX_SLOPE')
    c.add_argument('--country', dest='p_country', action="append", metavar='COUNTRY', help='Two-letter country code.')
    c.add_argument('--tag', dest='p_tag', action="append", metavar='TAG')
    c.add_argument('--created-by', dest='p_created_by', action="append", metavar='CREATED_BY')
    c.add_argument('--created-by-self', dest='p_created_by_self', action=argparse.BooleanOptionalAction)
    c.add_argument('--created-by-friends', dest='p_created_by_friends', action=argparse.BooleanOptionalAction)
    c.add_argument('--include-ridden-routes', dest='p_include_ridden_routes', action=argparse.BooleanOptionalAction)
    c.add_argument('--include-non-ar-routes', dest='p_include_non_ar_routes', action=argparse.BooleanOptionalAction)
    c.add_argument('--include-community-routes', dest='p_include_community_routes', action=argparse.BooleanOptionalAction)
    c.add_argument('--order-by', dest='p_order_by', choices=['ETA', 'DISTANCE', 'ELEVATION', 'RATING', 'NAME', 'ONLINE_RIDERS', 'CREATED_AT', 'PUBLISHED_AT'])
    c.add_argument('--order-dir', dest='p_order_dir', choices=['ASC', 'DESC'])
    c.add_argument('--offset', dest='p_offset', type=integer, metavar='OFFSET', help='How many items to skip.')
    c.set_defaults(handler=_run_routes_search_routes, flags={'search_query': '--search-query', 'min_distance': '--min-distance', 'max_distance': '--max-distance', 'min_elevation': '--min-elevation', 'max_elevation': '--max-elevation', 'min_avg_slope': '--min-avg-slope', 'max_avg_slope': '--max-avg-slope', 'min_max_slope': '--min-max-slope', 'max_max_slope': '--max-max-slope', 'country': '--country', 'tag': '--tag', 'created_by': '--created-by', 'created_by_self': '--created-by-self', 'created_by_friends': '--created-by-friends', 'include_ridden_routes': '--include-ridden-routes', 'include_non_ar_routes': '--include-non-ar-routes', 'include_community_routes': '--include-community-routes', 'order_by': '--order-by', 'order_dir': '--order-dir', 'offset': '--offset'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'routes_search_routes'})
    c = g_routes_commands.add_parser('get-collection', parents=[common], help='Get a route collection, such as `favourite` or `ride-later`.', description='Get a route collection, such as `favourite` or `ride-later`.', usage='%(prog)s SLUG [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes get-collection SLUG']), formatter_class=RAW)
    c.add_argument('p_slug', metavar='SLUG', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--slug', dest='p_slug', default=argparse.SUPPRESS, metavar='SLUG', help='same as SLUG')
    c.set_defaults(handler=_run_routes_get_collection, flags={'slug': '--slug'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'routes_get_collection'})
    c = g_routes_commands.add_parser('get-route', parents=[common], help='Get one route with its climbs, segments, and similar routes.', description='Get one route with its climbs, segments, and similar routes.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes get-route ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_routes_get_route, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'routes_get_route'})
    c = g_routes_commands.add_parser('get-route-summary', parents=[common], help="Get a route's summary and simplified profile.", description="Get a route's summary and simplified profile.", usage='%(prog)s ROUTE_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes get-route-summary ROUTE_ID']), formatter_class=RAW)
    c.add_argument('p_route_id', metavar='ROUTE_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--route-id', dest='p_route_id', default=argparse.SUPPRESS, metavar='ROUTE_ID', help='same as ROUTE_ID')
    c.set_defaults(handler=_run_routes_get_route_summary, flags={'route_id': '--route-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'routes_get_route_summary'})
    c = g_routes_commands.add_parser('get-route-rider-detail', parents=[common], help='Get your own results on a route.', description='Get your own results on a route.', usage='%(prog)s ROUTE_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes get-route-rider-detail ROUTE_ID']), formatter_class=RAW)
    c.add_argument('p_route_id', metavar='ROUTE_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--route-id', dest='p_route_id', default=argparse.SUPPRESS, metavar='ROUTE_ID', help='same as ROUTE_ID')
    c.set_defaults(handler=_run_routes_get_route_rider_detail, flags={'route_id': '--route-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'routes_get_route_rider_detail'})
    c = g_routes_commands.add_parser('get-leaderboard', parents=[common], help="Get a route's leaderboard.", description="Get a route's leaderboard.", usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes get-leaderboard ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--category', dest='p_category', choices=['MALE', 'FEMALE'], help='Only men or only women.')
    c.add_argument('--age-group', dest='p_age_group', choices=['17-29', '30-39', '40-49', '50-59', '60+'], help='Only riders of this age group.')
    c.add_argument('--friends-only', dest='p_friends_only', action=argparse.BooleanOptionalAction, help='Only riders who are your friends.')
    c.add_argument('--page', dest='p_page', type=integer, metavar='PAGE', help='Page number, from 1.')
    c.set_defaults(handler=_run_routes_get_leaderboard, flags={'id': '--id', 'category': '--category', 'age_group': '--age-group', 'friends_only': '--friends-only', 'page': '--page'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'routes_get_leaderboard'})
    c = g_routes_commands.add_parser('list-passes', parents=[common], help='List the recent rides of a route.', description='List the recent rides of a route.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes list-passes ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_routes_list_passes, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'routes_list_passes'})
    c = g_routes_commands.add_parser('list-segments', parents=[common], help="List a route's segments with their leaderboards.", description="List a route's segments with their leaderboards.", usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes list-segments ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_routes_list_segments, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'routes_list_segments'})
    c = g_routes_commands.add_parser('get-segment-leaderboard', parents=[common], help="Get a segment's 90-day leaderboard.", description="Get a segment's 90-day leaderboard.", usage='%(prog)s SEGMENT_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes get-segment-leaderboard SEGMENT_ID']), formatter_class=RAW)
    c.add_argument('p_segment_id', metavar='SEGMENT_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--segment-id', dest='p_segment_id', default=argparse.SUPPRESS, metavar='SEGMENT_ID', help='same as SEGMENT_ID')
    c.add_argument('--page', dest='p_page', type=integer, metavar='PAGE', help='Page number, from 1.')
    c.add_argument('--per-page', dest='p_per_page', type=integer, metavar='PER_PAGE', help='Items per page.')
    c.add_argument('--sex', dest='p_sex', choices=['MALE', 'FEMALE'], help='Only men or only women.')
    c.add_argument('--age-group', dest='p_age_group', choices=['17-29', '30-39', '40-49', '50-59', '60+'], help='Only riders of this age group.')
    c.add_argument('--friends-only', dest='p_friends_only', action=argparse.BooleanOptionalAction, help='Only riders who are your friends.')
    c.set_defaults(handler=_run_routes_get_segment_leaderboard, flags={'segment_id': '--segment-id', 'page': '--page', 'per_page': '--per-page', 'sex': '--sex', 'age_group': '--age-group', 'friends_only': '--friends-only'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'routes_get_segment_leaderboard'})
    c = g_routes_commands.add_parser('list-segment-passes', parents=[common], help='List your own times on a segment.', description='List your own times on a segment.', usage='%(prog)s SEGMENT_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes list-segment-passes SEGMENT_ID']), formatter_class=RAW)
    c.add_argument('p_segment_id', metavar='SEGMENT_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--segment-id', dest='p_segment_id', default=argparse.SUPPRESS, metavar='SEGMENT_ID', help='same as SEGMENT_ID')
    c.add_argument('--page', dest='p_page', type=integer, metavar='PAGE', help='Page number, from 1.')
    c.add_argument('--per-page', dest='p_per_page', type=integer, metavar='PER_PAGE', help='Items per page.')
    c.set_defaults(handler=_run_routes_list_segment_passes, flags={'segment_id': '--segment-id', 'page': '--page', 'per_page': '--per-page'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'routes_list_segment_passes'})
    c = g_routes_commands.add_parser('get-map', parents=[common], help="Get the route map: every route's position and the map settings.", description="Get the route map: every route's position and the map settings.", usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes get-map']), formatter_class=RAW)
    c.set_defaults(handler=_run_routes_get_map, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'routes_get_map'})
    c = g_routes_commands.add_parser('get-geometries', parents=[common], help='Get the map lines of routes.', description='Get the map lines of routes.', usage='%(prog)s --ids IDS [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes get-geometries --ids IDS']), formatter_class=RAW)
    c.add_argument('--ids', dest='p_ids', action="append", metavar='IDS', required=True)
    c.set_defaults(handler=_run_routes_get_geometries, flags={'ids': '--ids'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'routes_get_geometries'})
    c = g_routes_commands.add_parser('get-route-favorite-state', parents=[common], help='Check whether a route is in a collection.', description='Check whether a route is in a collection.', usage='%(prog)s COLLECTION_SLUG ROUTE_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes get-route-favorite-state COLLECTION_SLUG ROUTE_ID']), formatter_class=RAW)
    c.add_argument('p_collection_slug', metavar='COLLECTION_SLUG', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_route_id', metavar='ROUTE_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--collection-slug', dest='p_collection_slug', default=argparse.SUPPRESS, metavar='COLLECTION_SLUG', help='same as COLLECTION_SLUG')
    c.add_argument('--route-id', dest='p_route_id', default=argparse.SUPPRESS, metavar='ROUTE_ID', help='same as ROUTE_ID')
    c.set_defaults(handler=_run_routes_get_route_favorite_state, flags={'collection_slug': '--collection-slug', 'route_id': '--route-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'routes_get_route_favorite_state'})
    c = g_routes_commands.add_parser('add-to-collection', parents=[common], help='Add a route to a collection, such as `favourite` or `ride-later`.', description='Add a route to a collection, such as `favourite` or `ride-later`.', usage='%(prog)s COLLECTION_SLUG ROUTE_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes add-to-collection COLLECTION_SLUG ROUTE_ID', 'codapact-rouvy routes add-to-collection COLLECTION_SLUG ROUTE_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_collection_slug', metavar='COLLECTION_SLUG', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_route_id', metavar='ROUTE_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--collection-slug', dest='p_collection_slug', default=argparse.SUPPRESS, metavar='COLLECTION_SLUG', help='same as COLLECTION_SLUG')
    c.add_argument('--route-id', dest='p_route_id', default=argparse.SUPPRESS, metavar='ROUTE_ID', help='same as ROUTE_ID')
    c.set_defaults(handler=_run_routes_add_to_collection, flags={'collection_slug': '--collection-slug', 'route_id': '--route-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'routes_add_to_collection'})
    c = g_routes_commands.add_parser('remove-from-collection', parents=[common], help='Remove a route from a collection.', description='Remove a route from a collection.', usage='%(prog)s COLLECTION_SLUG ROUTE_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes remove-from-collection COLLECTION_SLUG ROUTE_ID --dry-run', 'codapact-rouvy routes remove-from-collection COLLECTION_SLUG ROUTE_ID --yes']), formatter_class=RAW)
    c.add_argument('p_collection_slug', metavar='COLLECTION_SLUG', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_route_id', metavar='ROUTE_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--collection-slug', dest='p_collection_slug', default=argparse.SUPPRESS, metavar='COLLECTION_SLUG', help='same as COLLECTION_SLUG')
    c.add_argument('--route-id', dest='p_route_id', default=argparse.SUPPRESS, metavar='ROUTE_ID', help='same as ROUTE_ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_routes_remove_from_collection, flags={'collection_slug': '--collection-slug', 'route_id': '--route-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'routes_remove_from_collection'})
    c = g_routes_commands.add_parser('import-route', parents=[common], help='Create a custom route from a GPX or FIT file.', description='Create a custom route from a GPX or FIT file.', usage='%(prog)s --route-file ROUTE_FILE --route-name ROUTE_NAME [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes import-route --route-file ROUTE_FILE --route-name ROUTE_NAME', 'codapact-rouvy routes import-route --route-file ROUTE_FILE --route-name ROUTE_NAME --dry-run']), formatter_class=RAW)
    c.add_argument('--route-file', dest='p_route_file', type=binary_value, metavar='ROUTE_FILE', required=True, help='A GPX or FIT file. On the command line: @PATH.')
    c.add_argument('--route-name', dest='p_route_name', metavar='ROUTE_NAME', required=True)
    c.add_argument('--elevation-snapping', dest='p_elevation_snapping', action=argparse.BooleanOptionalAction)
    c.set_defaults(handler=_run_routes_import_route, flags={'body.route_file': '--route-file', 'body.route_name': '--route-name', 'body.elevation_snapping': '--elevation-snapping'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'routes_import_route'})
    c = g_routes_commands.add_parser('update-map-settings', parents=[common], help='Change what the route map shows.', description='Change what the route map shows.', usage='%(prog)s --user-countries --include-user-completion [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy routes update-map-settings --user-countries --include-user-completion', 'codapact-rouvy routes update-map-settings --user-countries --include-user-completion --dry-run']), formatter_class=RAW)
    c.add_argument('--user-countries', dest='p_user_countries', action=argparse.BooleanOptionalAction, required=True)
    c.add_argument('--include-user-completion', dest='p_include_user_completion', action=argparse.BooleanOptionalAction, required=True)
    c.set_defaults(handler=_run_routes_update_map_settings, flags={'body.user_countries': '--user-countries', 'body.include_user_completion': '--include-user-completion'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'routes_update_map_settings'})
    g_training_plans = commands.add_parser('training-plans', help='get-registration, get-training-plan, join-training-plan, … (5 commands)', description="Run 'codapact-rouvy training-plans COMMAND --help' for a command's options and examples.")
    g_training_plans_commands = g_training_plans.add_subparsers(dest="g_training_plans", metavar="COMMAND", required=True)
    c = g_training_plans_commands.add_parser('list-training-plans', parents=[common], help='List training plans.', description='List training plans.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy training-plans list-training-plans']), formatter_class=RAW)
    c.set_defaults(handler=_run_training_plans_list_training_plans, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'training_plans_list_training_plans'})
    c = g_training_plans_commands.add_parser('get-training-plan', parents=[common], help='Get one training plan with its workouts.', description='Get one training plan with its workouts.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy training-plans get-training-plan ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_training_plans_get_training_plan, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'training_plans_get_training_plan'})
    c = g_training_plans_commands.add_parser('get-registration', parents=[common], help='Check whether you follow a training plan.', description='Check whether you follow a training plan.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy training-plans get-registration ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_training_plans_get_registration, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'training_plans_get_registration'})
    c = g_training_plans_commands.add_parser('join-training-plan', parents=[common], help='Start a training plan. Its workouts are added to the calendar.', description='Start a training plan. Its workouts are added to the calendar.', usage='%(prog)s ID --start-at START_AT [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy training-plans join-training-plan ID --start-at START_AT', 'codapact-rouvy training-plans join-training-plan ID --start-at START_AT --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--start-at', dest='p_start_at', metavar='START_AT', required=True, help='Date and time, such as 2027-03-01T17:00:00.000Z.')
    c.set_defaults(handler=_run_training_plans_join_training_plan, flags={'id': '--id', 'body.start_at': '--start-at'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'training_plans_join_training_plan'})
    c = g_training_plans_commands.add_parser('leave-training-plan', parents=[common], help='Leave a training plan.', description='Leave a training plan.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy training-plans leave-training-plan ID --dry-run', 'codapact-rouvy training-plans leave-training-plan ID --yes']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_training_plans_leave_training_plan, flags={'id': '--id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'training_plans_leave_training_plan'})
    g_workouts = commands.add_parser('workouts', help='add-to-collection, create-workout, delete-workout, … (13 commands)', description="Run 'codapact-rouvy workouts COMMAND --help' for a command's options and examples.")
    g_workouts_commands = g_workouts.add_subparsers(dest="g_workouts", metavar="COMMAND", required=True)
    c = g_workouts_commands.add_parser('get-workouts-home', parents=[common], help='Get the workouts page: recommended, latest, and featured workouts, and collections.', description='Get the workouts page: recommended, latest, and featured workouts, and\ncollections.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy workouts get-workouts-home']), formatter_class=RAW)
    c.set_defaults(handler=_run_workouts_get_workouts_home, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'workouts_get_workouts_home'})
    c = g_workouts_commands.add_parser('create-workout', parents=[common], help='Create a workout.', description='Create a workout.', usage='%(prog)s --name NAME --access {PUBLIC,PRIVATE,UNLISTED} --recommended-route-id RECOMMENDED_ROUTE_ID --segments @segments.json [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy workouts create-workout --name NAME --access PUBLIC --recommended-route-id RECOMMENDED_ROUTE_ID --segments @segments.json', 'codapact-rouvy workouts create-workout --name NAME --access PUBLIC --recommended-route-id RECOMMENDED_ROUTE_ID --segments @segments.json --dry-run']), formatter_class=RAW)
    c.add_argument('--name', dest='p_name', metavar='NAME', required=True)
    c.add_argument('--description', dest='p_description', metavar='DESCRIPTION')
    c.add_argument('--tags', dest='p_tags', action="append", metavar='TAGS')
    c.add_argument('--access', dest='p_access', choices=['PUBLIC', 'PRIVATE', 'UNLISTED'], required=True)
    c.add_argument('--recommended-route-id', dest='p_recommended_route_id', metavar='RECOMMENDED_ROUTE_ID', required=True)
    c.add_argument('--segments', dest='p_segments', type=json_present, metavar="JSON", required=True, help='JSON array of objects with duration*, interval_type*, primary_type*, primary_start, primary_end, secondary_min, secondary_max, secondary_type (* required). Schema: codapact-rouvy describe workouts create-workout')
    c.add_argument('--instructions', dest='p_instructions', type=json_present, metavar="JSON", help='JSON array of objects with text*, show_duration*, duration_from_start* (* required). Schema: codapact-rouvy describe workouts create-workout')
    c.set_defaults(handler=_run_workouts_create_workout, flags={'body.name': '--name', 'body.description': '--description', 'body.tags': '--tags', 'body.access': '--access', 'body.recommended_route_id': '--recommended-route-id', 'body.segments': '--segments', 'body.instructions': '--instructions'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'workouts_create_workout'})
    c = g_workouts_commands.add_parser('search-workouts', parents=[common], help='Search workouts.', description='Search workouts.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy workouts search-workouts']), formatter_class=RAW)
    c.add_argument('--search-query', dest='p_search_query', metavar='SEARCH_QUERY')
    c.add_argument('--workout-tags', dest='p_workout_tags', action="append", metavar='WORKOUT_TAGS')
    c.add_argument('--offset', dest='p_offset', type=integer, metavar='OFFSET', help='How many items to skip.')
    c.set_defaults(handler=_run_workouts_search_workouts, flags={'search_query': '--search-query', 'workout_tags': '--workout-tags', 'offset': '--offset'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'workouts_search_workouts'})
    c = g_workouts_commands.add_parser('get-collection', parents=[common], help='Get a workout collection, such as `favourite` or `recommended`.', description='Get a workout collection, such as `favourite` or `recommended`.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy workouts get-collection ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--order-by', dest='p_order_by', choices=['DURATION', 'DIFFICULTY', 'LATEST'])
    c.add_argument('--order-dir', dest='p_order_dir', choices=['ASC', 'DESC'])
    c.set_defaults(handler=_run_workouts_get_collection, flags={'id': '--id', 'order_by': '--order-by', 'order_dir': '--order-dir'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'workouts_get_collection'})
    c = g_workouts_commands.add_parser('get-workout', parents=[common], help='Get one workout with its intervals and instructions.', description='Get one workout with its intervals and instructions.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy workouts get-workout ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_workouts_get_workout, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'workouts_get_workout'})
    c = g_workouts_commands.add_parser('update-workout', parents=[common], help='Replace a workout you created.', description='Replace a workout you created.', usage='%(prog)s ID --name NAME --access {PUBLIC,PRIVATE,UNLISTED} --recommended-route-id RECOMMENDED_ROUTE_ID --segments @segments.json [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy workouts update-workout ID --name NAME --access PUBLIC --recommended-route-id RECOMMENDED_ROUTE_ID --segments @segments.json', 'codapact-rouvy workouts update-workout ID --name NAME --access PUBLIC --recommended-route-id RECOMMENDED_ROUTE_ID --segments @segments.json --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--name', dest='p_name', metavar='NAME', required=True)
    c.add_argument('--description', dest='p_description', metavar='DESCRIPTION')
    c.add_argument('--tags', dest='p_tags', action="append", metavar='TAGS')
    c.add_argument('--access', dest='p_access', choices=['PUBLIC', 'PRIVATE', 'UNLISTED'], required=True)
    c.add_argument('--recommended-route-id', dest='p_recommended_route_id', metavar='RECOMMENDED_ROUTE_ID', required=True)
    c.add_argument('--segments', dest='p_segments', type=json_present, metavar="JSON", required=True, help='JSON array of objects with duration*, interval_type*, primary_type*, primary_start, primary_end, secondary_min, secondary_max, secondary_type (* required). Schema: codapact-rouvy describe workouts update-workout')
    c.add_argument('--instructions', dest='p_instructions', type=json_present, metavar="JSON", help='JSON array of objects with text*, show_duration*, duration_from_start* (* required). Schema: codapact-rouvy describe workouts update-workout')
    c.set_defaults(handler=_run_workouts_update_workout, flags={'id': '--id', 'body.name': '--name', 'body.description': '--description', 'body.tags': '--tags', 'body.access': '--access', 'body.recommended_route_id': '--recommended-route-id', 'body.segments': '--segments', 'body.instructions': '--instructions'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'workouts_update_workout'})
    c = g_workouts_commands.add_parser('delete-workout', parents=[common], help='Delete a workout you created. This cannot be undone.', description='Delete a workout you created. This cannot be undone.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy workouts delete-workout ID --dry-run', 'codapact-rouvy workouts delete-workout ID --yes']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_workouts_delete_workout, flags={'id': '--id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'workouts_delete_workout'})
    c = g_workouts_commands.add_parser('get-workout-rider-detail', parents=[common], help='Get your own state for a workout.', description='Get your own state for a workout.', usage='%(prog)s WORKOUT_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy workouts get-workout-rider-detail WORKOUT_ID']), formatter_class=RAW)
    c.add_argument('p_workout_id', metavar='WORKOUT_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--workout-id', dest='p_workout_id', default=argparse.SUPPRESS, metavar='WORKOUT_ID', help='same as WORKOUT_ID')
    c.set_defaults(handler=_run_workouts_get_workout_rider_detail, flags={'workout_id': '--workout-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'workouts_get_workout_rider_detail'})
    c = g_workouts_commands.add_parser('get-workout-options', parents=[common], help='Get the values the workout editor accepts.', description='Get the values the workout editor accepts.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy workouts get-workout-options']), formatter_class=RAW)
    c.set_defaults(handler=_run_workouts_get_workout_options, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'workouts_get_workout_options'})
    c = g_workouts_commands.add_parser('import-workout', parents=[common], help='Create a workout from an ERG, MRC, or ZWO file.', description='Create a workout from an ERG, MRC, or ZWO file.', usage='%(prog)s --file FILE [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy workouts import-workout --file FILE', 'codapact-rouvy workouts import-workout --file FILE --dry-run']), formatter_class=RAW)
    c.add_argument('--file', dest='p_file', type=binary_value, metavar='FILE', required=True, help='An ERG, MRC, or ZWO file. On the command line: @PATH.')
    c.set_defaults(handler=_run_workouts_import_workout, flags={'body.file': '--file'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'workouts_import_workout'})
    c = g_workouts_commands.add_parser('get-workout-favorite-state', parents=[common], help='Check whether a workout is in a collection.', description='Check whether a workout is in a collection.', usage='%(prog)s COLLECTION_SLUG WORKOUT_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy workouts get-workout-favorite-state COLLECTION_SLUG WORKOUT_ID']), formatter_class=RAW)
    c.add_argument('p_collection_slug', metavar='COLLECTION_SLUG', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_workout_id', metavar='WORKOUT_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--collection-slug', dest='p_collection_slug', default=argparse.SUPPRESS, metavar='COLLECTION_SLUG', help='same as COLLECTION_SLUG')
    c.add_argument('--workout-id', dest='p_workout_id', default=argparse.SUPPRESS, metavar='WORKOUT_ID', help='same as WORKOUT_ID')
    c.set_defaults(handler=_run_workouts_get_workout_favorite_state, flags={'collection_slug': '--collection-slug', 'workout_id': '--workout-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'workouts_get_workout_favorite_state'})
    c = g_workouts_commands.add_parser('add-to-collection', parents=[common], help='Add a workout to a collection, such as `favourite`.', description='Add a workout to a collection, such as `favourite`.', usage='%(prog)s COLLECTION_SLUG WORKOUT_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy workouts add-to-collection COLLECTION_SLUG WORKOUT_ID', 'codapact-rouvy workouts add-to-collection COLLECTION_SLUG WORKOUT_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_collection_slug', metavar='COLLECTION_SLUG', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_workout_id', metavar='WORKOUT_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--collection-slug', dest='p_collection_slug', default=argparse.SUPPRESS, metavar='COLLECTION_SLUG', help='same as COLLECTION_SLUG')
    c.add_argument('--workout-id', dest='p_workout_id', default=argparse.SUPPRESS, metavar='WORKOUT_ID', help='same as WORKOUT_ID')
    c.set_defaults(handler=_run_workouts_add_to_collection, flags={'collection_slug': '--collection-slug', 'workout_id': '--workout-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'workouts_add_to_collection'})
    c = g_workouts_commands.add_parser('remove-from-collection', parents=[common], help='Remove a workout from a collection.', description='Remove a workout from a collection.', usage='%(prog)s COLLECTION_SLUG WORKOUT_ID [options]', epilog=RUNTIME.command_epilog(['codapact-rouvy workouts remove-from-collection COLLECTION_SLUG WORKOUT_ID --dry-run', 'codapact-rouvy workouts remove-from-collection COLLECTION_SLUG WORKOUT_ID --yes']), formatter_class=RAW)
    c.add_argument('p_collection_slug', metavar='COLLECTION_SLUG', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('p_workout_id', metavar='WORKOUT_ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--collection-slug', dest='p_collection_slug', default=argparse.SUPPRESS, metavar='COLLECTION_SLUG', help='same as COLLECTION_SLUG')
    c.add_argument('--workout-id', dest='p_workout_id', default=argparse.SUPPRESS, metavar='WORKOUT_ID', help='same as WORKOUT_ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_workouts_remove_from_collection, flags={'collection_slug': '--collection-slug', 'workout_id': '--workout-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'workouts_remove_from_collection'})
    RUNTIME.add_builtins(commands)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Parse arguments, run one command, and return the exit code."""
    return RUNTIME.main(
        build_parser, lambda options: Client(**options), _api_model, argv
    )
