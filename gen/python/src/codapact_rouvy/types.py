"""Types generated from the semantic model. Do not edit."""

# ruff: noqa: E501, UP013
from __future__ import annotations

from os import PathLike
from typing import (
    Any,
    Literal,
    NotRequired,
    TypedDict,
)

__all__ = ['FileContent', 'AccountConnectAppBody', 'AccountGetAccountResponse', 'AccountGetAccountResponseFooter', 'AccountGetAccountResponseFooterBottomLinksItem', 'AccountGetAccountResponseFooterGroupsItem', 'AccountGetAccountResponseFooterGroupsItemLinksItem', 'AccountGetAccountResponseFriendsPromise', 'AccountGetAccountResponsePaymentUpdatePromise', 'AccountGetNotificationSettingsResponse', 'AccountGetSettingsResponse', 'AccountGetZonesResponse', 'AccountGetZonesResponseConfig', 'AccountImportCareerDataBody', 'AccountImportCareerDataBodyUnits', 'AccountListConnectedAppsResponse', 'AccountListConnectedDevicesResponse', 'AccountListConnectedDevicesResponseDevicesItem', 'AccountMarkNotificationsSeenBody', 'AccountProfile', 'AccountSetAppDescriptionBody', 'AccountSetAppSyncBody', 'AccountUpdateBodyMetricsBody', 'AccountUpdateBodyMetricsBodyUnits', 'AccountUpdatePrivacyBody', 'AccountUpdatePrivacyBodyPrivacy', 'AccountUpdateProfileBody', 'AccountUpdateProfileBodyGender', 'AccountUpdateZonesBody', 'AccountUpdateZonesBodyFtpSource', 'AccountUpdateZonesBodyType', 'AccountUploadAvatarBody', 'Achievement', 'AchievementBadgeToReward', 'AchievementGoal', 'ActionResult', 'ActivitiesGetActivityResponse', 'ActivitiesGetActivityResponseActivityItemDetail', 'ActivitiesGetActivityResponseUserData', 'ActivitiesGetFeedResponse', 'ActivitiesGetFeedResponseCareerData', 'ActivitiesGetFeedResponseCareerDataHistoryData', 'ActivitiesGetFeedResponseCareerDataHistoryDataHistory', 'ActivitiesGetFeedResponseCommunityVotePromise', 'ActivitiesGetFeedResponseQuestsItem', 'ActivitiesGetFeedResponseShopPromo', 'ActivitiesGetFeedResponseSubscriptionSummary', 'ActivitiesGetFeedResponseUserStats', 'ActivitiesGetFeedResponseWrappedBanner', 'ActivitiesListActivitiesResponse', 'ActivitiesListFeedActivitiesResponse', 'ActivitiesListOutdoorActivitiesResponse', 'ActivitiesShareActivityBody', 'ActivityDetail', 'ActivityDetailGapsItem', 'ActivityDetailImagesItem', 'ActivityDetailTimeseriesItem', 'ActivitySummary', 'ActivitySummaryImagesItem', 'ActivityTotals', 'ActivityTotalsAggrs', 'ActivityTotalsHists', 'AssistantAskAssistantBody', 'Badge', 'CalendarCreateEntryBody', 'CalendarCreateEntryBodyEntityType', 'CalendarEvent', 'CalendarGetCalendarResponse', 'CalendarGetCalendarResponseChallengeRoutesWorkouts', 'CalendarGetCalendarResponseStatisticsPromise', 'CalendarGetCalendarResponseStatisticsPromiseMonthlyItem', 'CalendarGetCalendarResponseStatisticsPromiseYearlyItem', 'CalendarListScheduledEntriesResponse', 'CalendarRescheduleEntryBody', 'CalendarSearchItemsResponse', 'CalendarSearchItemsSearchType', 'CareerLevel', 'CareerSublevel', 'Challenge', 'ChallengeSummary', 'ChallengeSummarySegmentsItem', 'ChallengeSummaryTasksItem', 'ChallengeTasksItem', 'ChallengesGetChallengeResponse', 'ChallengesGetChallengesHomeResponse', 'ChallengesGetClubChallengeResponse', 'ChallengesGetClubChallengeResponseRoutes', 'ChallengesGetLongTermChallengeResponse', 'ChallengesGetResultsAgeGroup', 'ChallengesGetResultsCategory', 'ChallengesGetResultsResponse', 'ChallengesListChallengesResponse', 'ChallengesListChallengesStatus', 'ChallengesListCommunityContributorsAgeGroup', 'ChallengesListCommunityContributorsCategory', 'ChallengesListCommunityContributorsResponse', 'ChallengesListCommunityContributorsResponseResultsData', 'ClubChallenge', 'ClubChallengeRoute', 'ClubChallengeSummary', 'ClubLeaderboardEntry', 'CollectionSummary', 'CommunityGetContentPreviewsResponse', 'CommunityGetContentPreviewsResponsePreviewsValue', 'CommunityGetExploreResponse', 'CommunityGetExploreResponseQuestsItem', 'CommunityGetVotingResponse', 'CommunityGetVotingResponseSubscriptionSummary', 'CommunityVoteBody', 'ConnectedProvider', 'ConnectedProviderCustomSettings', 'ContributionEntry', 'DisplayMetric', 'EventDetail', 'EventInvitation', 'EventSummary', 'EventSummaryRouteGeometryItem', 'EventsAcceptInvitationBody', 'EventsCreateEventBody', 'EventsCreateEventBodyAccessibility', 'EventsCreateEventBodyType', 'EventsGetEventOptionsResponse', 'EventsGetEventOptionsResponseInitialData', 'EventsGetEventOptionsResponseMultilapRoutesItem', 'EventsGetEventResponse', 'EventsGetEventRiderDetailResponse', 'EventsGetEventsHomeResponse', 'EventsGetLeaderboardAgeGroup', 'EventsGetLeaderboardCategory', 'EventsGetLeaderboardResponse', 'EventsInviteRiderBody', 'EventsListRegistrationsResponse', 'EventsListRegistrationsResponseRegistrationsItem', 'EventsSearchEventsResponse', 'EventsSearchEventsResponseDefaultValues', 'EventsSearchEventsResponseDefaultValuesOffset', 'EventsSetLeaderBody', 'EventsShareWithClubBody', 'EventsUpdateEventBody', 'EventsUpdateEventBodyAccessibility', 'EventsUpdateEventBodyType', 'ExternalApp', 'FriendRequest', 'FriendsAcceptRequestBody', 'FriendsGetFriendsResponse', 'FriendsListFriendsResponse', 'FriendsSearchUsersResponse', 'FriendsSendRequestBody', 'Group', 'GroupBadge', 'GroupMember', 'GroupMemberStatus', 'GroupMembership', 'GroupMembershipMembership', 'GroupPermissions', 'GroupPermissionsCanComment', 'GroupPermissionsCanDeleteGroup', 'GroupPermissionsCanDeleteOwnPost', 'GroupPermissionsCanDeletePost', 'GroupPermissionsCanJoin', 'GroupPermissionsCanLeave', 'GroupPermissionsCanManageBlacklist', 'GroupPermissionsCanManageMembers', 'GroupPermissionsCanPinPost', 'GroupPermissionsCanPost', 'GroupPermissionsCanTransferOwnership', 'GroupPermissionsCanUpdateGroup', 'GroupPost', 'GroupsAcceptGroupInvitationBody', 'GroupsAcceptGroupInvitationBodyGroupType', 'GroupsCancelMembershipRequestBody', 'GroupsCancelMembershipRequestBodyGroupType', 'GroupsCreateClubBody', 'GroupsDeclineGroupInvitationBody', 'GroupsDeclineGroupInvitationBodyGroupType', 'GroupsDeleteGroupGroupType', 'GroupsGetClubDraftResponse', 'GroupsGetClubDraftResponseWizardState', 'GroupsGetClubDraftResponseWizardStateBasics', 'GroupsGetClubDraftResponseWizardStateLogo', 'GroupsGetClubLeaderboardResponse', 'GroupsGetClubResponse', 'GroupsGetClubResponseCursors', 'GroupsGetClubResponseLeaderboardPromise', 'GroupsGetClubResponseMembersPromise', 'GroupsGetCommunityDraftResponse', 'GroupsGetCommunityDraftResponseWizardState', 'GroupsGetCommunityDraftResponseWizardStateBasics', 'GroupsGetCommunityDraftResponseWizardStateImages', 'GroupsGetCommunityResponse', 'GroupsGetCommunityResponseCursors', 'GroupsGetCommunityResponseMembersPromise', 'GroupsGetMembershipConflictResponse', 'GroupsGetSocialHomeResponse', 'GroupsJoinGroupBody', 'GroupsJoinGroupBodyGroupType', 'GroupsLeaveGroupBody', 'GroupsLeaveGroupBodyGroupType', 'GroupsListClubMembersResponse', 'GroupsListCommunityMembersResponse', 'GroupsReportGroupBody', 'GroupsRequestMembershipBody', 'GroupsRequestMembershipBodyGroupType', 'GroupsRespondToJoinRequestBody', 'GroupsRespondToJoinRequestBodyIntent', 'GroupsSaveClubDraftBody', 'GroupsSaveClubDraftBodyAccess', 'GroupsSaveCommunityDraftBody', 'GroupsSearchClubsResponse', 'GroupsSearchCommunitiesResponse', 'GroupsSetClubLogoBody', 'GroupsSetClubMemberRoleBody', 'GroupsSetClubMemberRoleBodyRole', 'GroupsSetCommunityCoverBody', 'GroupsSetCommunityLogoBody', 'GroupsSetCommunityMemberRoleBody', 'GroupsSetCommunityMemberRoleBodyRole', 'GroupsTransferOwnershipBody', 'GroupsUpdateClubBody', 'GroupsUpdateClubBodyAccess', 'GroupsUpdateCommunityBody', 'Leaderboard', 'LeaderboardEntry', 'LongTermChallenge', 'LongTermChallengeContent', 'LongTermChallengeContentLongTermChallengeStagesItem', 'LongTermChallengeStagesItem', 'MetricRange', 'Notification', 'NotificationAction', 'NotificationNotificationCenter', 'NotificationNotificationCenterCustomPayload', 'NotificationNotificationCenterTeaser', 'NotificationNotificationCenterTeaserActionsItem', 'PeriodStatistics', 'PeriodStatisticsHighestTotalAscent', 'PeriodStatisticsLongestDistance', 'PeriodStatisticsTopCountriesItem', 'PeriodStatisticsTopRoutesItem', 'Poll', 'PollOption', 'PostComment', 'PostsCreateCommentBody', 'PostsCreatePostBody', 'PostsListCommentsResponse', 'PostsListCommentsResponseCursors', 'PostsReportCommentBody', 'PostsReportPostBody', 'ProfileGetAchievementsResponse', 'ProfileGetAchievementsResponseAchievements', 'ProfileGetAchievementsResponseTotals', 'ProfileGetCareerResponse', 'ProfileGetCareerResponseCareerComparison', 'ProfileGetOverviewResponse', 'ProfileGetOverviewResponseStatisticsPromise', 'ProfileGetOverviewResponseStatisticsPromiseMonthlyItem', 'ProfileGetOverviewResponseStatisticsPromiseYearlyItem', 'ProfileGetRiderOverviewResponse', 'ProfileGetRiderOverviewResponseStatisticsPromise', 'ProfileGetRiderOverviewResponseStatisticsPromiseMonthlyItem', 'ProfileGetRiderOverviewResponseStatisticsPromiseYearlyItem', 'ProfileGetRiderSocialResponse', 'ProfileGetRiderSocialResponseFriendsPromise', 'ProfileGetRiderSocialResponseGroupsPromise', 'ProfileGetSocialResponse', 'ProfileGetSocialResponseFriendsPromise', 'ProfileGetSocialResponseGroupsPromise', 'ProfileGetTrophiesResponse', 'ProfileGetTrophiesResponseTrophiesData', 'ProfileGetYearInReviewResponse', 'ProfileGetYearInReviewResponseFinalCard', 'ProfileGetYearInReviewResponseFinalCardShareCardsItem', 'ProfileGetYearInReviewResponseFinalCardShareCardsItemValues', 'ProfileGetYearInReviewResponseFinalCardSummary', 'ProfileGetYearInReviewResponseFinalCardSummaryBest', 'ProfileGetYearInReviewResponseFinalCardSummaryOthersItem', 'ProfileGetYearInReviewResponseInvite', 'ProfileGetYearInReviewResponsePreferences', 'ProfileGetYearInReviewResponseStatistics', 'ProfileGetYearInReviewResponseStatisticsActiveDays', 'ProfileGetYearInReviewResponseStatisticsHighestAscent', 'ProfileGetYearInReviewResponseStatisticsLongestRide', 'ProfileListTrophiesResponse', 'ProfileListTrophiesResponseTrophiesData', 'ProviderCollection', 'RecommendedRoute', 'RewardsRedeemOfferBody', 'Rider', 'RiderStatus', 'RiderSummary', 'RiderZones', 'RouteCollection', 'RouteDetail', 'RoutePass', 'RoutePoint', 'RouteSummary', 'RouteSummaryBoundingBox', 'RouteSummaryEndPoint', 'RouteSummaryStartPoint', 'RoutesGetCollectionResponse', 'RoutesGetGeometriesResponse', 'RoutesGetLeaderboardAgeGroup', 'RoutesGetLeaderboardCategory', 'RoutesGetLeaderboardResponse', 'RoutesGetMapResponse', 'RoutesGetMapResponseFormValues', 'RoutesGetMapResponseMapSettings', 'RoutesGetMapResponseRoutesGeoJson', 'RoutesGetMapResponseRoutesGeoJsonFeaturesItem', 'RoutesGetMapResponseRoutesGeoJsonFeaturesItemGeometry', 'RoutesGetMapResponseRoutesGeoJsonFeaturesItemProperties', 'RoutesGetRouteFavoriteStateResponse', 'RoutesGetRouteResponse', 'RoutesGetRouteRiderDetailResponse', 'RoutesGetRouteSummaryResponse', 'RoutesGetRoutesHomeResponse', 'RoutesGetRoutesHomeResponseFeaturedRouteCreatorsPromiseItem', 'RoutesGetSegmentLeaderboardAgeGroup', 'RoutesGetSegmentLeaderboardResponse', 'RoutesGetSegmentLeaderboardSex', 'RoutesImportRouteBody', 'RoutesListPassesResponse', 'RoutesListPassesResponseMyOrFriendPassesResult', 'RoutesListPassesResponseRecentPassesResult', 'RoutesListSegmentPassesResponse', 'RoutesListSegmentPassesResponseResultsData', 'RoutesListSegmentsResponse', 'RoutesSearchRoutesOrderBy', 'RoutesSearchRoutesOrderDir', 'RoutesSearchRoutesResponse', 'RoutesSearchRoutesResponseFormValues', 'RoutesUpdateMapSettingsBody', 'ScheduledEntry', 'Segment', 'SegmentLeaderboard', 'SegmentLeaderboardUserPasses', 'Tag', 'TrainingInsight', 'TrainingPlan', 'TrainingPlanBlock', 'TrainingPlanBlockTrainingUnitsItem', 'TrainingPlanTagsItem', 'TrainingPlansGetRegistrationResponse', 'TrainingPlansGetTrainingPlanResponse', 'TrainingPlansJoinTrainingPlanBody', 'TrainingPlansListTrainingPlansResponse', 'TrainingPlansListTrainingPlansResponseFilterOptions', 'Trophy', 'TrophyActivityOverview', 'WeekStats', 'WeekStatsActivityTypeStats', 'WeekStatsActivityTypeStatsEvent', 'WeekStatsActivityTypeStatsOutdoor', 'WeekStatsActivityTypeStatsRide', 'WeekStatsActivityTypeStatsWorkout', 'WorkoutCollection', 'WorkoutDetail', 'WorkoutDetailCreatedBy', 'WorkoutDetailInstructionsItem', 'WorkoutInstruction', 'WorkoutInterval', 'WorkoutMetrics', 'WorkoutSegmentInput', 'WorkoutSegmentInputIntervalType', 'WorkoutSegmentInputPrimaryType', 'WorkoutSegmentInputSecondaryType', 'WorkoutSummary', 'WorkoutsCreateWorkoutBody', 'WorkoutsCreateWorkoutBodyAccess', 'WorkoutsGetCollectionOrderBy', 'WorkoutsGetCollectionOrderDir', 'WorkoutsGetCollectionResponse', 'WorkoutsGetCollectionResponseSortingCriteria', 'WorkoutsGetWorkoutFavoriteStateResponse', 'WorkoutsGetWorkoutOptionsResponse', 'WorkoutsGetWorkoutOptionsResponseRoute', 'WorkoutsGetWorkoutResponse', 'WorkoutsGetWorkoutResponseWorkoutFtp', 'WorkoutsGetWorkoutRiderDetailResponse', 'WorkoutsGetWorkoutsHomeResponse', 'WorkoutsImportWorkoutBody', 'WorkoutsSearchWorkoutsResponse', 'WorkoutsSearchWorkoutsResponseFormValues', 'WorkoutsUpdateWorkoutBody', 'WorkoutsUpdateWorkoutBodyAccess', 'ZoneLimits', 'ZoneSettings', 'ZoneSettingsDefaultZonesItem', 'ZoneSettingsZonesItem']

type FileContent = str | bytes | PathLike[str]

AccountConnectAppBody = TypedDict(
    'AccountConnectAppBody',
    {
    'redirect_url': NotRequired["str"],
    },
)

AccountGetAccountResponse = TypedDict(
    'AccountGetAccountResponse',
    {
    'first_name': NotRequired["str"],
    'last_name': NotRequired["str"],
    'avatar_url': NotRequired["Any"],
    'email': NotRequired["str"],
    'user_profile': NotRequired["AccountProfile"],
    'loyalty_level_promise': NotRequired["float"],
    'payment_update_promise': NotRequired["AccountGetAccountResponsePaymentUpdatePromise"],
    'online_friends_count': NotRequired["int"],
    'footer': NotRequired["AccountGetAccountResponseFooter | None"],
    'notifications_promise': NotRequired["list[Notification]"],
    'friends_promise': NotRequired["AccountGetAccountResponseFriendsPromise"],
    'layout': NotRequired["str"],
    'profile_completed': NotRequired["bool"],
    'is_ai_support_agent_enabled': NotRequired["bool"],
    'is_community_voting_enabled': NotRequired["bool"],
    'is_social_features_enabled': NotRequired["bool"],
    'is_enhanced_video_enabled': NotRequired["bool"],
    'is_mute_event_invites_enabled': NotRequired["bool"],
    'is_new_rtl_enabled': NotRequired["bool"],
    },
)

AccountGetAccountResponseFooter = TypedDict(
    'AccountGetAccountResponseFooter',
    {
    'groups': NotRequired["list[AccountGetAccountResponseFooterGroupsItem]"],
    'bottom_links': NotRequired["list[AccountGetAccountResponseFooterBottomLinksItem]"],
    },
)

AccountGetAccountResponseFooterBottomLinksItem = TypedDict(
    'AccountGetAccountResponseFooterBottomLinksItem',
    {
    'title': NotRequired["str"],
    'url': NotRequired["str"],
    },
)

AccountGetAccountResponseFooterGroupsItem = TypedDict(
    'AccountGetAccountResponseFooterGroupsItem',
    {
    'title': NotRequired["str"],
    'links': NotRequired["list[AccountGetAccountResponseFooterGroupsItemLinksItem]"],
    },
)

AccountGetAccountResponseFooterGroupsItemLinksItem = TypedDict(
    'AccountGetAccountResponseFooterGroupsItemLinksItem',
    {
    'title': NotRequired["str"],
    'url': NotRequired["str"],
    },
)

AccountGetAccountResponseFriendsPromise = TypedDict(
    'AccountGetAccountResponseFriendsPromise',
    {
    'data': NotRequired["list[Rider]"],
    'total': NotRequired["int"],
    },
)

AccountGetAccountResponsePaymentUpdatePromise = TypedDict(
    'AccountGetAccountResponsePaymentUpdatePromise',
    {
    'checked': NotRequired["bool"],
    'show': NotRequired["bool"],
    },
)

AccountGetNotificationSettingsResponse = TypedDict(
    'AccountGetNotificationSettingsResponse',
    {
    'muted_users': NotRequired["list[Any]"],
    },
)

AccountGetSettingsResponse = TypedDict(
    'AccountGetSettingsResponse',
    {
    'email': NotRequired["str"],
    'user_profile': NotRequired["AccountProfile"],
    'club': NotRequired["Any"],
    'show_marketing_form': NotRequired["bool"],
    'user_timezone': NotRequired["str"],
    'locale': NotRequired["str"],
    },
)

AccountGetZonesResponse = TypedDict(
    'AccountGetZonesResponse',
    {
    'config': NotRequired["AccountGetZonesResponseConfig"],
    },
)

AccountGetZonesResponseConfig = TypedDict(
    'AccountGetZonesResponseConfig',
    {
    'heart_rate': NotRequired["ZoneSettings"],
    'power': NotRequired["ZoneSettings"],
    },
)

AccountImportCareerDataBody = TypedDict(
    'AccountImportCareerDataBody',
    {
    'units': "AccountImportCareerDataBodyUnits",
    'total_distance': "float",
    'total_elevation': "float",
    'screenshot': "FileContent",
    },
)

type AccountImportCareerDataBodyUnits = Literal['METRIC', 'IMPERIAL']

AccountListConnectedAppsResponse = TypedDict(
    'AccountListConnectedAppsResponse',
    {
    'active_providers': NotRequired["list[ConnectedProvider]"],
    'available_providers': NotRequired["list[ConnectedProvider]"],
    'external_apps': NotRequired["list[Any]"],
    'available_external_apps': NotRequired["list[ExternalApp]"],
    },
)

AccountListConnectedDevicesResponse = TypedDict(
    'AccountListConnectedDevicesResponse',
    {
    'devices': NotRequired["list[AccountListConnectedDevicesResponseDevicesItem]"],
    },
)

AccountListConnectedDevicesResponseDevicesItem = TypedDict(
    'AccountListConnectedDevicesResponseDevicesItem',
    {
    'device_id': NotRequired["str"],
    'device_name': NotRequired["str"],
    },
)

AccountMarkNotificationsSeenBody = TypedDict(
    'AccountMarkNotificationsSeenBody',
    {
    'notification_ids': "list[str]",
    },
)

AccountProfile = TypedDict(
    'AccountProfile',
    {
    'firebase_uid': NotRequired["str"],
    'units': NotRequired["str"],
    'ftp': NotRequired["int"],
    'ftp_source': NotRequired["str"],
    'weight': NotRequired["float"],
    'max_heart_rate': NotRequired["float"],
    'user_name': NotRequired["str"],
    'birth_date': NotRequired["str"],
    'country_iso_code': NotRequired["str"],
    'first_name': NotRequired["str"],
    'last_name': NotRequired["str"],
    'team': NotRequired["str"],
    'account_privacy': NotRequired["str"],
    'timezone': NotRequired["str"],
    'language': NotRequired["str"],
    'avatar_url': NotRequired["Any"],
    'gender': NotRequired["str"],
    'height': NotRequired["float"],
    'account_set': NotRequired["bool"],
    },
)

AccountSetAppDescriptionBody = TypedDict(
    'AccountSetAppDescriptionBody',
    {
    'generate_description': "bool",
    },
)

AccountSetAppSyncBody = TypedDict(
    'AccountSetAppSyncBody',
    {
    'sync': "bool",
    },
)

AccountUpdateBodyMetricsBody = TypedDict(
    'AccountUpdateBodyMetricsBody',
    {
    'weight': "float",
    'height': "float",
    'units': "AccountUpdateBodyMetricsBodyUnits",
    },
)

type AccountUpdateBodyMetricsBodyUnits = Literal['METRIC', 'IMPERIAL']

AccountUpdatePrivacyBody = TypedDict(
    'AccountUpdatePrivacyBody',
    {
    'privacy': "AccountUpdatePrivacyBodyPrivacy",
    },
)

type AccountUpdatePrivacyBodyPrivacy = Literal['PUBLIC', 'PRIVATE']

AccountUpdateProfileBody = TypedDict(
    'AccountUpdateProfileBody',
    {
    'current_username': NotRequired["str"],
    'username': "str",
    'first_name': NotRequired["str"],
    'last_name': NotRequired["str"],
    'country_iso_code': "str",
    'gender': "AccountUpdateProfileBodyGender",
    'date_of_birth': NotRequired["str"],
    'timezone': "str",
    'language': "str",
    },
)

type AccountUpdateProfileBodyGender = Literal['MALE', 'FEMALE']

AccountUpdateZonesBody = TypedDict(
    'AccountUpdateZonesBody',
    {
    'type': "AccountUpdateZonesBodyType",
    'zones': "list[float]",
    'old_value': NotRequired["float"],
    'value': NotRequired["float"],
    'ftp_source': NotRequired["AccountUpdateZonesBodyFtpSource"],
    },
)

type AccountUpdateZonesBodyFtpSource = Literal['ESTIMATED', 'MANUAL']

type AccountUpdateZonesBodyType = Literal['power', 'heartRate']

AccountUploadAvatarBody = TypedDict(
    'AccountUploadAvatarBody',
    {
    'avatar': "FileContent",
    },
)

Achievement = TypedDict(
    'Achievement',
    {
    'id': NotRequired["str"],
    'title': NotRequired["str"],
    'experience': NotRequired["int"],
    'coins': NotRequired["int"],
    'points': NotRequired["int"],
    'successor_of': NotRequired["str | None"],
    'notification_only': NotRequired["bool"],
    'badge_to_reward': NotRequired["AchievementBadgeToReward"],
    'goal': NotRequired["AchievementGoal"],
    'unlocked': NotRequired["bool"],
    },
)

AchievementBadgeToReward = TypedDict(
    'AchievementBadgeToReward',
    {
    'url': NotRequired["str"],
    'url_inactive': NotRequired["str"],
    },
)

AchievementGoal = TypedDict(
    'AchievementGoal',
    {
    'goal_id': NotRequired["str"],
    'target': NotRequired["float"],
    'value': NotRequired["float"],
    'is_completed': NotRequired["bool"],
    },
)

ActionResult = TypedDict(
    'ActionResult',
    {
    'redirect': NotRequired["str"],
    'status': NotRequired["str"],
    },
)
"""What the site answered to a change: where it would go next, or what it returned."""

ActivitiesGetActivityResponse = TypedDict(
    'ActivitiesGetActivityResponse',
    {
    'activity': NotRequired["ActivityDetail"],
    'providers': NotRequired["list[ConnectedProvider]"],
    'export_link': NotRequired["str"],
    'activity_item_detail': NotRequired["ActivitiesGetActivityResponseActivityItemDetail"],
    'user_ftp': NotRequired["float"],
    'user_max_hr': NotRequired["float"],
    'user_data': NotRequired["ActivitiesGetActivityResponseUserData"],
    'workout_segments_in_watts': NotRequired["list[WorkoutInterval]"],
    'workout_segments': NotRequired["list[WorkoutInterval]"],
    'activity_total_time_in_sec': NotRequired["float"],
    'activity_total_distance': NotRequired["float"],
    'workout_detail': NotRequired["WorkoutDetail"],
    'route': NotRequired["RouteDetail"],
    'geometry': NotRequired["list[RoutePoint]"],
    'leaderboard_data': NotRequired["list[Any]"],
    'leaderboard_user_context_data': NotRequired["Any"],
    'event_detail': NotRequired["Any"],
    'current_user_uid': NotRequired["str"],
    'friends_ids': NotRequired["list[Any]"],
    'is_owner': NotRequired["bool"],
    'nearby_riders_with_relations_promise': NotRequired["list[Any]"],
    'execution_score_enabled': NotRequired["bool"],
    },
)

ActivitiesGetActivityResponseActivityItemDetail = TypedDict(
    'ActivitiesGetActivityResponseActivityItemDetail',
    {
    'label': NotRequired["str"],
    'link': NotRequired["str"],
    'thumbnail': NotRequired["Any"],
    'workout': NotRequired["WorkoutSummary"],
    },
)

ActivitiesGetActivityResponseUserData = TypedDict(
    'ActivitiesGetActivityResponseUserData',
    {
    'ftp': NotRequired["int"],
    'weight': NotRequired["float"],
    'zone_values': NotRequired["ZoneLimits"],
    },
)

ActivitiesGetFeedResponse = TypedDict(
    'ActivitiesGetFeedResponse',
    {
    'user_stats': NotRequired["ActivitiesGetFeedResponseUserStats"],
    'career_data': NotRequired["ActivitiesGetFeedResponseCareerData"],
    'global_challenge_promise': NotRequired["Any"],
    'activities_promise': NotRequired["list[ActivitySummary]"],
    'has_too_many_friends': NotRequired["bool"],
    'training_insights_promise': NotRequired["list[Any]"],
    'banners_data': NotRequired["dict[str, bool]"],
    'subscription_summary': NotRequired["ActivitiesGetFeedResponseSubscriptionSummary"],
    'wrapped_banner': NotRequired["ActivitiesGetFeedResponseWrappedBanner"],
    'show_rcc_banner': NotRequired["bool"],
    'show_crm_banners': NotRequired["bool"],
    'show_training_insights': NotRequired["bool"],
    'new_rtl': NotRequired["bool"],
    'quests': NotRequired["list[ActivitiesGetFeedResponseQuestsItem]"],
    'shop_promo': NotRequired["ActivitiesGetFeedResponseShopPromo"],
    'community_vote_promise': NotRequired["ActivitiesGetFeedResponseCommunityVotePromise"],
    'club_challenge': NotRequired["ClubChallengeSummary"],
    },
)

ActivitiesGetFeedResponseCareerData = TypedDict(
    'ActivitiesGetFeedResponseCareerData',
    {
    'history_data': NotRequired["ActivitiesGetFeedResponseCareerDataHistoryData"],
    'career_levels': NotRequired["list[CareerLevel]"],
    },
)

ActivitiesGetFeedResponseCareerDataHistoryData = TypedDict(
    'ActivitiesGetFeedResponseCareerDataHistoryData',
    {
    'current_points': NotRequired["float"],
    'experience': NotRequired["int"],
    'history': NotRequired["ActivitiesGetFeedResponseCareerDataHistoryDataHistory"],
    },
)

ActivitiesGetFeedResponseCareerDataHistoryDataHistory = TypedDict(
    'ActivitiesGetFeedResponseCareerDataHistoryDataHistory',
    {
    'level_1': NotRequired["str"],
    'level_10': NotRequired["str"],
    'level_11': NotRequired["str"],
    'level_12': NotRequired["str"],
    'level_13': NotRequired["str"],
    'level_14': NotRequired["str"],
    'level_15': NotRequired["str"],
    'level_16': NotRequired["str"],
    'level_17': NotRequired["str"],
    'level_18': NotRequired["str"],
    'level_19': NotRequired["str"],
    'level_2': NotRequired["str"],
    'level_3': NotRequired["str"],
    'level_4': NotRequired["str"],
    'level_5': NotRequired["str"],
    'level_6': NotRequired["str"],
    'level_7': NotRequired["str"],
    'level_8': NotRequired["str"],
    'level_9': NotRequired["str"],
    },
)

ActivitiesGetFeedResponseCommunityVotePromise = TypedDict(
    'ActivitiesGetFeedResponseCommunityVotePromise',
    {
    'poll': NotRequired["Poll"],
    'voted': NotRequired["bool"],
    },
)

ActivitiesGetFeedResponseQuestsItem = TypedDict(
    'ActivitiesGetFeedResponseQuestsItem',
    {
    'id': NotRequired["str"],
    'title': NotRequired["str"],
    'description': NotRequired["str"],
    'button_link': NotRequired["str"],
    'button_text': NotRequired["str"],
    },
)

ActivitiesGetFeedResponseShopPromo = TypedDict(
    'ActivitiesGetFeedResponseShopPromo',
    {
    'flag_value': NotRequired["str"],
    'variant': NotRequired["str"],
    },
)

ActivitiesGetFeedResponseSubscriptionSummary = TypedDict(
    'ActivitiesGetFeedResponseSubscriptionSummary',
    {
    'has_available_subscription': NotRequired["bool"],
    'is_trial': NotRequired["bool"],
    'expires_in_seconds': NotRequired["float"],
    'is_owner': NotRequired["bool"],
    'is_paused': NotRequired["bool"],
    'item_id': NotRequired["str"],
    },
)

ActivitiesGetFeedResponseUserStats = TypedDict(
    'ActivitiesGetFeedResponseUserStats',
    {
    'last_30_days': NotRequired["list[DisplayMetric]"],
    'lifetime': NotRequired["list[DisplayMetric]"],
    },
)

ActivitiesGetFeedResponseWrappedBanner = TypedDict(
    'ActivitiesGetFeedResponseWrappedBanner',
    {
    'year': NotRequired["int"],
    'ride_done': NotRequired["bool"],
    },
)

ActivitiesListActivitiesResponse = TypedDict(
    'ActivitiesListActivitiesResponse',
    {
    'activities': NotRequired["list[ActivitySummary]"],
    'offset': NotRequired["int"],
    'error': NotRequired["Any"],
    },
)

ActivitiesListFeedActivitiesResponse = TypedDict(
    'ActivitiesListFeedActivitiesResponse',
    {
    'activities': NotRequired["list[ActivitySummary]"],
    'all_activities': NotRequired["bool"],
    'offset': NotRequired["int"],
    },
)

ActivitiesListOutdoorActivitiesResponse = TypedDict(
    'ActivitiesListOutdoorActivitiesResponse',
    {
    'outdoor_activities': NotRequired["list[Any]"],
    'offset': NotRequired["int"],
    'error': NotRequired["Any"],
    },
)

ActivitiesShareActivityBody = TypedDict(
    'ActivitiesShareActivityBody',
    {
    'provider_id': "str",
    },
)

ActivityDetail = TypedDict(
    'ActivityDetail',
    {
    'id': NotRequired["str"],
    'title': NotRequired["str"],
    'training': NotRequired["str"],
    'start_utc': NotRequired["str"],
    'start_date_display': NotRequired["str"],
    'coins': NotRequired["int"],
    'experience': NotRequired["int"],
    'training_score': NotRequired["float"],
    'images': NotRequired["list[ActivityDetailImagesItem]"],
    'user': NotRequired["Rider"],
    'total': NotRequired["ActivityTotals"],
    'route_estimated_time_sec': NotRequired["float"],
    'route_id': NotRequired["str"],
    'workout_id': NotRequired["str"],
    'route_thumbnail': NotRequired["str"],
    'check_status': NotRequired["str"],
    'failed_validators': NotRequired["list[Any]"],
    'drafting': NotRequired["bool"],
    'event_session_id': NotRequired["Any"],
    'execution_score': NotRequired["float"],
    'rate_of_perceived_exertion': NotRequired["Any"],
    'laps': NotRequired["list[Any]"],
    'timeseries': NotRequired["list[ActivityDetailTimeseriesItem]"],
    'gaps': NotRequired["list[ActivityDetailGapsItem]"],
    'segments_passes': NotRequired["list[Any]"],
    'route': NotRequired["RouteDetail"],
    },
)

ActivityDetailGapsItem = TypedDict(
    'ActivityDetailGapsItem',
    {
    'type': NotRequired["str"],
    'from_sec': NotRequired["float"],
    'to_sec': NotRequired["float"],
    'duration_sec': NotRequired["float"],
    },
)

ActivityDetailImagesItem = TypedDict(
    'ActivityDetailImagesItem',
    {
    'url': NotRequired["str"],
    'thumbnail_url': NotRequired["str"],
    },
)

ActivityDetailTimeseriesItem = TypedDict(
    'ActivityDetailTimeseriesItem',
    {
    'key': NotRequired["str"],
    'values': NotRequired["list[float]"],
    },
)

ActivitySummary = TypedDict(
    'ActivitySummary',
    {
    'id': NotRequired["str"],
    'title': NotRequired["str"],
    'training': NotRequired["str"],
    'start_utc': NotRequired["str"],
    'start_date_display': NotRequired["str"],
    'coins': NotRequired["int"],
    'experience': NotRequired["int"],
    'training_score': NotRequired["float"],
    'images': NotRequired["list[ActivitySummaryImagesItem]"],
    'user': NotRequired["Rider"],
    'total': NotRequired["ActivityTotals"],
    'route_estimated_time_sec': NotRequired["float"],
    'route_id': NotRequired["str"],
    'workout_id': NotRequired["str | None"],
    'route_thumbnail': NotRequired["str"],
    },
)

ActivitySummaryImagesItem = TypedDict(
    'ActivitySummaryImagesItem',
    {
    'url': NotRequired["str"],
    'thumbnail_url': NotRequired["str"],
    },
)

ActivityTotals = TypedDict(
    'ActivityTotals',
    {
    'dist_m': NotRequired["float"],
    'elev_m': NotRequired["float"],
    'k_cal': NotRequired["float"],
    'moving_time_sec': NotRequired["float"],
    'longest_ride': NotRequired["float"],
    'tss': NotRequired["float"],
    'if': NotRequired["float"],
    'route_id': NotRequired["str"],
    'start_utc': NotRequired["str"],
    'if_2': NotRequired["float"],
    'np': NotRequired["float"],
    'pp': NotRequired["list[float]"],
    'tss_2': NotRequired["float"],
    'elapsed_time_sec': NotRequired["float"],
    'zero_w_time_sec': NotRequired["float"],
    'aggrs': NotRequired["ActivityTotalsAggrs"],
    'hists': NotRequired["ActivityTotalsHists"],
    },
)

ActivityTotalsAggrs = TypedDict(
    'ActivityTotalsAggrs',
    {
    'cad_rpm': NotRequired["MetricRange"],
    'hr': NotRequired["MetricRange"],
    'pwr_w': NotRequired["MetricRange"],
    'spd_ms': NotRequired["MetricRange"],
    },
)

ActivityTotalsHists = TypedDict(
    'ActivityTotalsHists',
    {
    'hr': NotRequired["list[float]"],
    'pwr': NotRequired["list[float]"],
    },
)

AssistantAskAssistantBody = TypedDict(
    'AssistantAskAssistantBody',
    {
    'message': "str",
    },
)

Badge = TypedDict(
    'Badge',
    {
    'id': NotRequired["str"],
    'title': NotRequired["str"],
    'url': NotRequired["str"],
    'url_svg': NotRequired["str"],
    },
)

CalendarCreateEntryBody = TypedDict(
    'CalendarCreateEntryBody',
    {
    'entity_type': "CalendarCreateEntryBodyEntityType",
    'entity_id': "str",
    'schedule_at': "str",
    },
)

type CalendarCreateEntryBodyEntityType = Literal['ROUTE', 'WORKOUT']

CalendarEvent = TypedDict(
    'CalendarEvent',
    {
    'id': NotRequired["str"],
    'name': NotRequired["str"],
    'start_datetime': NotRequired["str"],
    'event_date': NotRequired["str"],
    'start_time_label': NotRequired["str"],
    'type': NotRequired["str"],
    'distance': NotRequired["float"],
    'total_distance': NotRequired["float"],
    'coins': NotRequired["int"],
    'elevation': NotRequired["float"],
    'total_elevation': NotRequired["float"],
    'is_invited': NotRequired["bool"],
    'detail_link': NotRequired["str"],
    'translated_name': NotRequired["bool"],
    'is_loading': NotRequired["bool"],
    'duration': NotRequired["float"],
    'experience': NotRequired["int"],
    'source': NotRequired["str"],
    'eta': NotRequired["float"],
    'total_eta': NotRequired["float"],
    },
)

CalendarGetCalendarResponse = TypedDict(
    'CalendarGetCalendarResponse',
    {
    'current_year': NotRequired["float"],
    'current_month': NotRequired["float"],
    'week_index': NotRequired["float"],
    'favorite_workouts': NotRequired["list[Any]"],
    'favorite_routes': NotRequired["list[RouteSummary]"],
    'recommended_workouts': NotRequired["list[WorkoutSummary]"],
    'recommended_routes': NotRequired["list[RouteSummary]"],
    'challenge_routes_workouts': NotRequired["CalendarGetCalendarResponseChallengeRoutesWorkouts"],
    'statistics_promise': NotRequired["CalendarGetCalendarResponseStatisticsPromise"],
    'timezone': NotRequired["str"],
    'calendar_events': NotRequired["list[CalendarEvent]"],
    },
)

CalendarGetCalendarResponseChallengeRoutesWorkouts = TypedDict(
    'CalendarGetCalendarResponseChallengeRoutesWorkouts',
    {
    'routes': NotRequired["list[Any]"],
    'workouts': NotRequired["list[Any]"],
    },
)

CalendarGetCalendarResponseStatisticsPromise = TypedDict(
    'CalendarGetCalendarResponseStatisticsPromise',
    {
    'yearly': NotRequired["list[CalendarGetCalendarResponseStatisticsPromiseYearlyItem]"],
    'monthly': NotRequired["list[CalendarGetCalendarResponseStatisticsPromiseMonthlyItem]"],
    },
)

CalendarGetCalendarResponseStatisticsPromiseMonthlyItem = TypedDict(
    'CalendarGetCalendarResponseStatisticsPromiseMonthlyItem',
    {
    'type': NotRequired["str"],
    'value': NotRequired["float"],
    },
)

CalendarGetCalendarResponseStatisticsPromiseYearlyItem = TypedDict(
    'CalendarGetCalendarResponseStatisticsPromiseYearlyItem',
    {
    'type': NotRequired["str"],
    'value': NotRequired["float"],
    },
)

CalendarListScheduledEntriesResponse = TypedDict(
    'CalendarListScheduledEntriesResponse',
    {
    'error': NotRequired["Any"],
    'entries': NotRequired["list[ScheduledEntry]"],
    },
)

CalendarRescheduleEntryBody = TypedDict(
    'CalendarRescheduleEntryBody',
    {
    'new_schedule_at': "str",
    'current_schedule_at': NotRequired["str"],
    'time_offset_ms': NotRequired["int"],
    },
)

CalendarSearchItemsResponse = TypedDict(
    'CalendarSearchItemsResponse',
    {
    'routes': NotRequired["list[RouteSummary]"],
    'workouts': NotRequired["list[Any]"],
    },
)

type CalendarSearchItemsSearchType = Literal['routes', 'workouts']

CareerLevel = TypedDict(
    'CareerLevel',
    {
    'id': NotRequired["str"],
    'title': NotRequired["str"],
    'color': NotRequired["str"],
    'badge': NotRequired["Badge"],
    'sublevels': NotRequired["list[CareerSublevel]"],
    },
)

CareerSublevel = TypedDict(
    'CareerSublevel',
    {
    'id': NotRequired["str"],
    'title': NotRequired["str"],
    'badge': NotRequired["Badge"],
    'points': NotRequired["int"],
    'completed': NotRequired["str | None"],
    },
)

Challenge = TypedDict(
    'Challenge',
    {
    'id': NotRequired["str"],
    'title': NotRequired["str"],
    'experience': NotRequired["int"],
    'coins': NotRequired["int"],
    'registered_count': NotRequired["int"],
    'start_date_time': NotRequired["str"],
    'end_date_time': NotRequired["str"],
    'registered': NotRequired["bool"],
    'state': NotRequired["str"],
    'user_status': NotRequired["str"],
    'description': NotRequired["str"],
    'long_description': NotRequired["str"],
    'detail_description': NotRequired["str"],
    'image': NotRequired["str"],
    'prizes': NotRequired["list[Any]"],
    'tasks': NotRequired["list[ChallengeTasksItem]"],
    },
)

ChallengeSummary = TypedDict(
    'ChallengeSummary',
    {
    'id': NotRequired["str"],
    'title': NotRequired["str"],
    'registered_count': NotRequired["int"],
    'logo': NotRequired["str"],
    'experience': NotRequired["int"],
    'coins': NotRequired["int"],
    'state': NotRequired["str"],
    'user_status': NotRequired["str"],
    'start_date_time': NotRequired["str"],
    'end_date_time': NotRequired["str"],
    'tasks': NotRequired["list[ChallengeSummaryTasksItem]"],
    'registered': NotRequired["bool"],
    'image': NotRequired["str"],
    'segments': NotRequired["list[ChallengeSummarySegmentsItem]"],
    'is_past': NotRequired["bool"],
    'target_date_distance': NotRequired["str"],
    'is_upcoming': NotRequired["bool"],
    'joined': NotRequired["bool"],
    'is_done': NotRequired["bool"],
    },
)

ChallengeSummarySegmentsItem = TypedDict(
    'ChallengeSummarySegmentsItem',
    {
    'completed': NotRequired["bool"],
    'target': NotRequired["float"],
    'value': NotRequired["float"],
    },
)

ChallengeSummaryTasksItem = TypedDict(
    'ChallengeSummaryTasksItem',
    {
    'completed': NotRequired["bool"],
    'target': NotRequired["float | None"],
    'value': NotRequired["float | None"],
    },
)

ChallengeTasksItem = TypedDict(
    'ChallengeTasksItem',
    {
    'task_type': NotRequired["str"],
    'completed': NotRequired["bool"],
    'route': NotRequired["RouteSummary"],
    },
)

ChallengesGetChallengeResponse = TypedDict(
    'ChallengesGetChallengeResponse',
    {
    'challenge': NotRequired["Challenge"],
    'current_url': NotRequired["str"],
    'prompt_registration': NotRequired["bool"],
    'user_metrics': NotRequired["WorkoutMetrics"],
    'long_description': NotRequired["Any"],
    },
)

ChallengesGetChallengesHomeResponse = TypedDict(
    'ChallengesGetChallengesHomeResponse',
    {
    'locale': NotRequired["str"],
    'featured_challenges': NotRequired["list[ChallengeSummary]"],
    'long_term_challenges': NotRequired["list[LongTermChallenge]"],
    'global_challenge': NotRequired["Any"],
    'club_challenge': NotRequired["ClubChallengeSummary"],
    'joined_challenges_promise': NotRequired["list[Any]"],
    'available_challenges_promise': NotRequired["list[ChallengeSummary]"],
    'finished_challenges_promise': NotRequired["list[ChallengeSummary]"],
    },
)

ChallengesGetClubChallengeResponse = TypedDict(
    'ChallengesGetClubChallengeResponse',
    {
    'challenge': NotRequired["ClubChallenge"],
    'club_result': NotRequired["Any"],
    'clubs_count': NotRequired["int"],
    'leaderboard_unavailable': NotRequired["bool"],
    'club_progress': NotRequired["Any"],
    'club_name': NotRequired["Any"],
    'club_points': NotRequired["float"],
    'shows_tabs': NotRequired["bool"],
    'view': NotRequired["str"],
    'routes': NotRequired["ChallengesGetClubChallengeResponseRoutes"],
    },
)

ChallengesGetClubChallengeResponseRoutes = TypedDict(
    'ChallengesGetClubChallengeResponseRoutes',
    {
    'routes': NotRequired["list[ClubChallengeRoute]"],
    'picked_count': NotRequired["int"],
    'my_picked_count': NotRequired["int"],
    'can_pick': NotRequired["bool"],
    'can_release': NotRequired["bool"],
    'can_release_teammates': NotRequired["bool"],
    },
)

ChallengesGetLongTermChallengeResponse = TypedDict(
    'ChallengesGetLongTermChallengeResponse',
    {
    'long_term_challenge': NotRequired["LongTermChallenge"],
    'long_description': NotRequired["Any"],
    'current_url': NotRequired["str"],
    'user_metrics': NotRequired["WorkoutMetrics"],
    'locale': NotRequired["str"],
    'slug': NotRequired["str"],
    'has_started': NotRequired["bool"],
    },
)

type ChallengesGetResultsAgeGroup = Literal['17-29', '30-39', '40-49', '50-59', '60+']

type ChallengesGetResultsCategory = Literal['MALE', 'FEMALE']

ChallengesGetResultsResponse = TypedDict(
    'ChallengesGetResultsResponse',
    {
    'challenge': NotRequired["Challenge"],
    'results_data': NotRequired["Leaderboard"],
    'current_page': NotRequired["float"],
    'current_user_uid': NotRequired["str"],
    },
)

ChallengesListChallengesResponse = TypedDict(
    'ChallengesListChallengesResponse',
    {
    'challenges': NotRequired["list[ChallengeSummary]"],
    'page': NotRequired["int"],
    'status': NotRequired["str"],
    },
)

type ChallengesListChallengesStatus = Literal['available', 'open', 'finished']

type ChallengesListCommunityContributorsAgeGroup = Literal['17-29', '30-39', '40-49', '50-59', '60+']

type ChallengesListCommunityContributorsCategory = Literal['MALE', 'FEMALE']

ChallengesListCommunityContributorsResponse = TypedDict(
    'ChallengesListCommunityContributorsResponse',
    {
    'results_data': NotRequired["ChallengesListCommunityContributorsResponseResultsData"],
    'current_page': NotRequired["float"],
    'current_user_uid': NotRequired["str"],
    },
)

ChallengesListCommunityContributorsResponseResultsData = TypedDict(
    'ChallengesListCommunityContributorsResponseResultsData',
    {
    'results': NotRequired["list[ContributionEntry]"],
    'total': NotRequired["int"],
    },
)

ClubChallenge = TypedDict(
    'ClubChallenge',
    {
    'id': NotRequired["str"],
    'phase': NotRequired["str"],
    'end_date_utc': NotRequired["str"],
    'riding_starts_at_utc': NotRequired["str"],
    'route_ids': NotRequired["list[str]"],
    'routes_count': NotRequired["int"],
    'min_locked_to_complete': NotRequired["float"],
    'max_locked_by_user': NotRequired["float"],
    'title': NotRequired["str"],
    'description': NotRequired["str"],
    'image_url': NotRequired["str"],
    'logo_url': NotRequired["str"],
    'end_date': NotRequired["str"],
    },
)

ClubChallengeRoute = TypedDict(
    'ClubChallengeRoute',
    {
    'id': NotRequired["str"],
    'name': NotRequired["str"],
    'image_url': NotRequired["str"],
    'simplified_geometry': NotRequired["list[RoutePoint]"],
    'distance_meters': NotRequired["float"],
    'elevation_meters': NotRequired["float"],
    'estimated_time_seconds': NotRequired["float"],
    'finish_time_seconds': NotRequired["Any"],
    'coins': NotRequired["int"],
    'bonus_xp': NotRequired["float"],
    'status': NotRequired["str"],
    'picked_by': NotRequired["Any"],
    'completed': NotRequired["bool"],
    },
)

ClubChallengeSummary = TypedDict(
    'ClubChallengeSummary',
    {
    'id': NotRequired["str"],
    'phase': NotRequired["str"],
    'title': NotRequired["str"],
    'image_url': NotRequired["str"],
    'banner_image_url': NotRequired["str"],
    'logo_url': NotRequired["str"],
    'countdown': NotRequired["str"],
    'has_club': NotRequired["bool"],
    'preparation_enabled': NotRequired["bool"],
    'club_completed_all': NotRequired["Any"],
    'club_qualified': NotRequired["Any"],
    'club_id': NotRequired["Any"],
    'club_progress': NotRequired["Any"],
    'club_too_small': NotRequired["Any"],
    'min_active_members': NotRequired["float"],
    'routes_count': NotRequired["int"],
    'max_locked_by_user': NotRequired["float"],
    'min_locked_to_complete': NotRequired["float"],
    },
)

ClubLeaderboardEntry = TypedDict(
    'ClubLeaderboardEntry',
    {
    'user_id': NotRequired["str"],
    'distance_meters': NotRequired["float"],
    'indoor_distance_meters': NotRequired["float"],
    'outdoor_distance_meters': NotRequired["float"],
    'elevation_gain': NotRequired["float"],
    'active_time_seconds': NotRequired["float"],
    'active_days': NotRequired["float"],
    'member_since': NotRequired["str"],
    'role': NotRequired["str"],
    'user': NotRequired["GroupMember"],
    'is_friend': NotRequired["bool"],
    'is_current_user': NotRequired["bool"],
    },
)

CollectionSummary = TypedDict(
    'CollectionSummary',
    {
    'slug': NotRequired["str"],
    'name': NotRequired["str"],
    'picture_url': NotRequired["str | None"],
    'collection_type': NotRequired["str"],
    'is_editable': NotRequired["bool"],
    'items_count': NotRequired["int"],
    'description': NotRequired["str"],
    },
)

CommunityGetContentPreviewsResponse = TypedDict(
    'CommunityGetContentPreviewsResponse',
    {
    'previews': NotRequired["dict[str, CommunityGetContentPreviewsResponsePreviewsValue]"],
    },
)

CommunityGetContentPreviewsResponsePreviewsValue = TypedDict(
    'CommunityGetContentPreviewsResponsePreviewsValue',
    {
    'type': NotRequired["str"],
    'title': NotRequired["str"],
    'image_url': NotRequired["str"],
    },
)

CommunityGetExploreResponse = TypedDict(
    'CommunityGetExploreResponse',
    {
    'quests': NotRequired["list[CommunityGetExploreResponseQuestsItem]"],
    },
)

CommunityGetExploreResponseQuestsItem = TypedDict(
    'CommunityGetExploreResponseQuestsItem',
    {
    'id': NotRequired["str"],
    'title': NotRequired["str"],
    'description': NotRequired["str"],
    'button_link': NotRequired["str"],
    'button_text': NotRequired["str"],
    },
)

CommunityGetVotingResponse = TypedDict(
    'CommunityGetVotingResponse',
    {
    'active_polls': NotRequired["list[Any]"],
    'past_polls': NotRequired["list[Poll]"],
    'voted_in_polls': NotRequired["dict[str, Any]"],
    'subscription_summary': NotRequired["CommunityGetVotingResponseSubscriptionSummary"],
    },
)

CommunityGetVotingResponseSubscriptionSummary = TypedDict(
    'CommunityGetVotingResponseSubscriptionSummary',
    {
    'has_available_subscription': NotRequired["bool"],
    'is_trial': NotRequired["bool"],
    'expires_in_seconds': NotRequired["float"],
    'is_owner': NotRequired["bool"],
    'is_paused': NotRequired["bool"],
    'item_id': NotRequired["str"],
    },
)

CommunityVoteBody = TypedDict(
    'CommunityVoteBody',
    {
    'option_id': "str",
    },
)

ConnectedProvider = TypedDict(
    'ConnectedProvider',
    {
    'provider_id': NotRequired["str"],
    'status': NotRequired["str"],
    'upload_mode': NotRequired["str | None"],
    'supports_activity_upload': NotRequired["bool"],
    'custom_settings': NotRequired["ConnectedProviderCustomSettings"],
    'logo_path': NotRequired["str"],
    'name': NotRequired["str"],
    'is_sync_compatible_workout': NotRequired["bool"],
    'description': NotRequired["str"],
    },
)

ConnectedProviderCustomSettings = TypedDict(
    'ConnectedProviderCustomSettings',
    {
    'generate_description': NotRequired["Any"],
    },
)

ContributionEntry = TypedDict(
    'ContributionEntry',
    {
    'firebase_uid': NotRequired["str"],
    'username': NotRequired["str"],
    'avatar_url': NotRequired["str | None"],
    'country_code': NotRequired["str"],
    'position': NotRequired["int"],
    'gender': NotRequired["str"],
    'age_group': NotRequired["str"],
    'total_contributed_metres': NotRequired["float"],
    'is_current_user': NotRequired["bool"],
    'is_friend': NotRequired["bool"],
    },
)

DisplayMetric = TypedDict(
    'DisplayMetric',
    {
    'title': NotRequired["str"],
    'icon_url': NotRequired["str"],
    'type': NotRequired["str"],
    'value': NotRequired["float"],
    },
)

EventDetail = TypedDict(
    'EventDetail',
    {
    'start_date_time': NotRequired["str"],
    'start_date_formatted': NotRequired["str"],
    'status': NotRequired["str"],
    'registrations_count': NotRequired["int"],
    'coins_for_completion': NotRequired["int"],
    'experience': NotRequired["int"],
    'is_user_registered': NotRequired["bool"],
    'leader': NotRequired["Rider"],
    'id': NotRequired["str"],
    'title': NotRequired["str"],
    'type': NotRequired["str"],
    'official': NotRequired["bool"],
    'laps': NotRequired["int"],
    'distance_in_meters': NotRequired["float"],
    'elevation_in_meters': NotRequired["float"],
    'is_drafting': NotRequired["bool"],
    'smart_trainers_only': NotRequired["bool"],
    'capacity': NotRequired["int"],
    'late_start_offset_seconds': NotRequired["float"],
    'entering_offset_seconds': NotRequired["float"],
    'password_protected': NotRequired["bool"],
    'content': NotRequired["Any"],
    'accessibility': NotRequired["str"],
    'author': NotRequired["Rider"],
    'route': NotRequired["RouteDetail"],
    'session_id': NotRequired["str"],
    'event_id': NotRequired["str"],
    'optimized_route_thumbnail_large': NotRequired["str"],
    },
)

EventInvitation = TypedDict(
    'EventInvitation',
    {
    'id': NotRequired["str"],
    'event_session': NotRequired["EventSummary"],
    'inviter_firebase_uid': NotRequired["str"],
    },
)

EventSummary = TypedDict(
    'EventSummary',
    {
    'id': NotRequired["str"],
    'title': NotRequired["str"],
    'type': NotRequired["str"],
    'joined': NotRequired["bool"],
    'is_drafting': NotRequired["bool"],
    'smart_trainers_only': NotRequired["bool"],
    'official': NotRequired["bool"],
    'status': NotRequired["str"],
    'start_date_time': NotRequired["str"],
    'registrations_count': NotRequired["int"],
    'laps': NotRequired["int"],
    'distance_in_meters': NotRequired["float"],
    'elevation_in_meters': NotRequired["float"],
    'coins_for_completion': NotRequired["int"],
    'route_geometry': NotRequired["list[EventSummaryRouteGeometryItem]"],
    'bg_image': NotRequired["str"],
    'countdown': NotRequired["str"],
    'start_date_formatted': NotRequired["str"],
    'accessibility': NotRequired["str"],
    'experience': NotRequired["int"],
    },
)

EventSummaryRouteGeometryItem = TypedDict(
    'EventSummaryRouteGeometryItem',
    {
    'altitude': NotRequired["float"],
    'distance': NotRequired["float"],
    },
)

EventsAcceptInvitationBody = TypedDict(
    'EventsAcceptInvitationBody',
    {
    'session_id': "str",
    },
)

EventsCreateEventBody = TypedDict(
    'EventsCreateEventBody',
    {
    'route_id': "str",
    'title': "str",
    'type': "EventsCreateEventBodyType",
    'accessibility': "EventsCreateEventBodyAccessibility",
    'date_time_local': "str",
    'date_time_offset': "int",
    'laps_count': NotRequired["int"],
    'is_multilap': NotRequired["bool"],
    'disable_drafting': NotRequired["bool"],
    'smart_trainers_only': NotRequired["bool"],
    },
)

type EventsCreateEventBodyAccessibility = Literal['PUBLIC', 'PRIVATE', 'PROTECTED']

type EventsCreateEventBodyType = Literal['RACE', 'GROUP_RIDE']

EventsGetEventOptionsResponse = TypedDict(
    'EventsGetEventOptionsResponse',
    {
    'is_edit': NotRequired["bool"],
    'initial_data': NotRequired["EventsGetEventOptionsResponseInitialData"],
    'can_delete': NotRequired["bool"],
    'is_editable': NotRequired["bool"],
    'multilap_routes': NotRequired["list[EventsGetEventOptionsResponseMultilapRoutesItem]"],
    },
)

EventsGetEventOptionsResponseInitialData = TypedDict(
    'EventsGetEventOptionsResponseInitialData',
    {
    'type': NotRequired["str"],
    'accessibility': NotRequired["str"],
    'laps_count': NotRequired["int"],
    },
)

EventsGetEventOptionsResponseMultilapRoutesItem = TypedDict(
    'EventsGetEventOptionsResponseMultilapRoutesItem',
    {
    'id': NotRequired["str"],
    'name': NotRequired["str"],
    'bg_image': NotRequired["str"],
    },
)

EventsGetEventResponse = TypedDict(
    'EventsGetEventResponse',
    {
    'event': NotRequired["EventDetail"],
    'current_url': NotRequired["str"],
    'friends_ids': NotRequired["list[str]"],
    'start_date_time': NotRequired["str"],
    'countdown': NotRequired["str"],
    'registered': NotRequired["bool"],
    'prompt_registration': NotRequired["bool"],
    'error': NotRequired["Any"],
    'show_download_activities': NotRequired["bool"],
    'is_editable': NotRequired["bool"],
    'can_delete': NotRequired["bool"],
    'current_user_uid': NotRequired["str"],
    'registration_open': NotRequired["bool"],
    'capacity_reached': NotRequired["bool"],
    'start_date_display': NotRequired["str"],
    'is_author': NotRequired["bool"],
    'started': NotRequired["bool"],
    'can_join': NotRequired["bool"],
    'profile_setup_link': NotRequired["str"],
    'is_mobile': NotRequired["bool"],
    'route_climbs_enabled': NotRequired["bool"],
    },
)

EventsGetEventRiderDetailResponse = TypedDict(
    'EventsGetEventRiderDetailResponse',
    {
    'event_session': NotRequired["EventSummary"],
    },
)

EventsGetEventsHomeResponse = TypedDict(
    'EventsGetEventsHomeResponse',
    {
    'featured_events': NotRequired["list[EventSummary]"],
    'event_invites_promise': NotRequired["list[EventInvitation]"],
    'joined_events_promise': NotRequired["list[Any]"],
    'upcoming_events_promise': NotRequired["list[EventSummary]"],
    'current_events_promise': NotRequired["list[EventSummary]"],
    'finished_events_promise': NotRequired["list[EventSummary]"],
    },
)

type EventsGetLeaderboardAgeGroup = Literal['17-29', '30-39', '40-49', '50-59', '60+']

type EventsGetLeaderboardCategory = Literal['MALE', 'FEMALE']

EventsGetLeaderboardResponse = TypedDict(
    'EventsGetLeaderboardResponse',
    {
    'event_session_id': NotRequired["str"],
    'results_data': NotRequired["Leaderboard"],
    'current_page': NotRequired["float"],
    },
)

EventsInviteRiderBody = TypedDict(
    'EventsInviteRiderBody',
    {
    'uid': "str",
    },
)

EventsListRegistrationsResponse = TypedDict(
    'EventsListRegistrationsResponse',
    {
    'registrations': NotRequired["list[EventsListRegistrationsResponseRegistrationsItem]"],
    },
)

EventsListRegistrationsResponseRegistrationsItem = TypedDict(
    'EventsListRegistrationsResponseRegistrationsItem',
    {
    'id': NotRequired["str"],
    'status': NotRequired["str"],
    'user': NotRequired["Rider"],
    },
)

EventsSearchEventsResponse = TypedDict(
    'EventsSearchEventsResponse',
    {
    'selected_users': NotRequired["list[Any]"],
    'total': NotRequired["int"],
    'events': NotRequired["list[EventSummary]"],
    'default_values': NotRequired["EventsSearchEventsResponseDefaultValues"],
    },
)

EventsSearchEventsResponseDefaultValues = TypedDict(
    'EventsSearchEventsResponseDefaultValues',
    {
    'search_query': NotRequired["str"],
    'non_drafting': NotRequired["bool"],
    'official': NotRequired["bool"],
    'smart_trainers_only': NotRequired["bool"],
    'joined': NotRequired["bool"],
    'date_range': NotRequired["str"],
    'created_by_friends_of': NotRequired["bool"],
    'created_by_self': NotRequired["bool"],
    'created_by': NotRequired["list[Any]"],
    'date_from': NotRequired["str"],
    'time_from': NotRequired["str"],
    'date_to': NotRequired["str"],
    'time_to': NotRequired["str"],
    'offset': NotRequired["EventsSearchEventsResponseDefaultValuesOffset"],
    },
)

type EventsSearchEventsResponseDefaultValuesOffset = int | str

EventsSetLeaderBody = TypedDict(
    'EventsSetLeaderBody',
    {
    'firebase_uid': "str",
    },
)

EventsShareWithClubBody = TypedDict(
    'EventsShareWithClubBody',
    {
    'invite_members': "bool",
    'post_to_feed': "bool",
    },
)

EventsUpdateEventBody = TypedDict(
    'EventsUpdateEventBody',
    {
    'route_id': "str",
    'title': "str",
    'type': "EventsUpdateEventBodyType",
    'accessibility': "EventsUpdateEventBodyAccessibility",
    'date_time_local': "str",
    'date_time_offset': "int",
    'laps_count': NotRequired["int"],
    'is_multilap': NotRequired["bool"],
    'disable_drafting': NotRequired["bool"],
    'smart_trainers_only': NotRequired["bool"],
    },
)

type EventsUpdateEventBodyAccessibility = Literal['PUBLIC', 'PRIVATE', 'PROTECTED']

type EventsUpdateEventBodyType = Literal['RACE', 'GROUP_RIDE']

ExternalApp = TypedDict(
    'ExternalApp',
    {
    'client_id': NotRequired["str"],
    'name': NotRequired["str"],
    'logo_url': NotRequired["str"],
    'connect_url': NotRequired["str"],
    },
)

FriendRequest = TypedDict(
    'FriendRequest',
    {
    'id': NotRequired["str"],
    'from_firebase_uid': NotRequired["str"],
    'to_firebase_uid': NotRequired["str"],
    'state': NotRequired["str"],
    'from_user': NotRequired["Rider"],
    'to_user': NotRequired["Rider"],
    },
)

FriendsAcceptRequestBody = TypedDict(
    'FriendsAcceptRequestBody',
    {
    'friend_id': "str",
    },
)

FriendsGetFriendsResponse = TypedDict(
    'FriendsGetFriendsResponse',
    {
    'friends': NotRequired["list[Rider]"],
    'total': NotRequired["int"],
    'friend_requests': NotRequired["list[FriendRequest]"],
    'uid': NotRequired["str"],
    },
)

FriendsListFriendsResponse = TypedDict(
    'FriendsListFriendsResponse',
    {
    'friends': NotRequired["list[Rider]"],
    'offset': NotRequired["int"],
    'has_more': NotRequired["bool"],
    },
)

FriendsSearchUsersResponse = TypedDict(
    'FriendsSearchUsersResponse',
    {
    'query': NotRequired["str"],
    'users': NotRequired["list[Rider]"],
    'offset': NotRequired["int"],
    'has_more': NotRequired["bool"],
    },
)

FriendsSendRequestBody = TypedDict(
    'FriendsSendRequestBody',
    {
    'username': NotRequired["str"],
    },
)

Group = TypedDict(
    'Group',
    {
    'id': NotRequired["str"],
    'name': NotRequired["str"],
    'description': NotRequired["str"],
    'type': NotRequired["str"],
    'tag': NotRequired["str | None"],
    'logo_url': NotRequired["str | None"],
    'cover_image_url': NotRequired["str | None"],
    'labels': NotRequired["list[str]"],
    'country': NotRequired["str | None"],
    'multinational': NotRequired["bool"],
    'access_level': NotRequired["str"],
    'feed_posting_mode': NotRequired["str"],
    'members_count': NotRequired["int"],
    'approval_status': NotRequired["str"],
    'created_at': NotRequired["str"],
    'updated_at': NotRequired["str"],
    'restriction_type': NotRequired["str"],
    },
)

GroupBadge = TypedDict(
    'GroupBadge',
    {
    'id': NotRequired["str"],
    'name': NotRequired["str"],
    'logo_url': NotRequired["str"],
    },
)

GroupMember = TypedDict(
    'GroupMember',
    {
    'firebase_uid': NotRequired["str"],
    'username': NotRequired["str"],
    'first_name': NotRequired["str | None"],
    'last_name': NotRequired["str | None"],
    'gender': NotRequired["str"],
    'country_code': NotRequired["str"],
    'avatar': NotRequired["str | None"],
    'career_badge_url': NotRequired["str"],
    'age_group': NotRequired["str"],
    'is_private': NotRequired["bool"],
    'status': NotRequired["GroupMemberStatus"],
    'role': NotRequired["str"],
    },
)

GroupMemberStatus = TypedDict(
    'GroupMemberStatus',
    {
    'value': NotRequired["str"],
    'activity_date': NotRequired["str"],
    },
)

GroupMembership = TypedDict(
    'GroupMembership',
    {
    'group_id': NotRequired["str"],
    'group_type': NotRequired["str"],
    'membership': NotRequired["GroupMembershipMembership"],
    'permissions': NotRequired["GroupPermissions"],
    },
)

GroupMembershipMembership = TypedDict(
    'GroupMembershipMembership',
    {
    'is_member': NotRequired["bool"],
    },
)

GroupPermissions = TypedDict(
    'GroupPermissions',
    {
    'can_join': NotRequired["GroupPermissionsCanJoin"],
    'can_leave': NotRequired["GroupPermissionsCanLeave"],
    'can_post': NotRequired["GroupPermissionsCanPost"],
    'can_comment': NotRequired["GroupPermissionsCanComment"],
    'can_delete_post': NotRequired["GroupPermissionsCanDeletePost"],
    'can_delete_own_post': NotRequired["GroupPermissionsCanDeleteOwnPost"],
    'can_manage_members': NotRequired["GroupPermissionsCanManageMembers"],
    'can_update_group': NotRequired["GroupPermissionsCanUpdateGroup"],
    'can_transfer_ownership': NotRequired["GroupPermissionsCanTransferOwnership"],
    'can_manage_blacklist': NotRequired["GroupPermissionsCanManageBlacklist"],
    'can_pin_post': NotRequired["GroupPermissionsCanPinPost"],
    'can_delete_group': NotRequired["GroupPermissionsCanDeleteGroup"],
    },
)

GroupPermissionsCanComment = TypedDict(
    'GroupPermissionsCanComment',
    {
    'allowed': NotRequired["bool"],
    'reason': NotRequired["str"],
    },
)

GroupPermissionsCanDeleteGroup = TypedDict(
    'GroupPermissionsCanDeleteGroup',
    {
    'allowed': NotRequired["bool"],
    'reason': NotRequired["str"],
    },
)

GroupPermissionsCanDeleteOwnPost = TypedDict(
    'GroupPermissionsCanDeleteOwnPost',
    {
    'allowed': NotRequired["bool"],
    'reason': NotRequired["str"],
    },
)

GroupPermissionsCanDeletePost = TypedDict(
    'GroupPermissionsCanDeletePost',
    {
    'allowed': NotRequired["bool"],
    'reason': NotRequired["str"],
    },
)

GroupPermissionsCanJoin = TypedDict(
    'GroupPermissionsCanJoin',
    {
    'allowed': NotRequired["bool"],
    },
)

GroupPermissionsCanLeave = TypedDict(
    'GroupPermissionsCanLeave',
    {
    'allowed': NotRequired["bool"],
    'reason': NotRequired["str"],
    },
)

GroupPermissionsCanManageBlacklist = TypedDict(
    'GroupPermissionsCanManageBlacklist',
    {
    'allowed': NotRequired["bool"],
    'reason': NotRequired["str"],
    },
)

GroupPermissionsCanManageMembers = TypedDict(
    'GroupPermissionsCanManageMembers',
    {
    'allowed': NotRequired["bool"],
    'reason': NotRequired["str"],
    },
)

GroupPermissionsCanPinPost = TypedDict(
    'GroupPermissionsCanPinPost',
    {
    'allowed': NotRequired["bool"],
    'reason': NotRequired["str"],
    },
)

GroupPermissionsCanPost = TypedDict(
    'GroupPermissionsCanPost',
    {
    'allowed': NotRequired["bool"],
    'reason': NotRequired["str"],
    },
)

GroupPermissionsCanTransferOwnership = TypedDict(
    'GroupPermissionsCanTransferOwnership',
    {
    'allowed': NotRequired["bool"],
    'reason': NotRequired["str"],
    },
)

GroupPermissionsCanUpdateGroup = TypedDict(
    'GroupPermissionsCanUpdateGroup',
    {
    'allowed': NotRequired["bool"],
    'reason': NotRequired["str"],
    },
)

GroupPost = TypedDict(
    'GroupPost',
    {
    'id': NotRequired["str"],
    'author': NotRequired["Rider"],
    'content': NotRequired["str"],
    'created_at': NotRequired["str"],
    'updated_at': NotRequired["str"],
    'group_id': NotRequired["str"],
    'parent_id': NotRequired["Any"],
    'is_pinned': NotRequired["bool"],
    'comments_count': NotRequired["int"],
    'recent_comments': NotRequired["list[PostComment]"],
    'recent_comments_next_cursor': NotRequired["str | None"],
    },
)

GroupsAcceptGroupInvitationBody = TypedDict(
    'GroupsAcceptGroupInvitationBody',
    {
    'group_type': "GroupsAcceptGroupInvitationBodyGroupType",
    'request_id': "str",
    'force_join': NotRequired["bool"],
    },
)

type GroupsAcceptGroupInvitationBodyGroupType = Literal['CLUB', 'COMMUNITY']

GroupsCancelMembershipRequestBody = TypedDict(
    'GroupsCancelMembershipRequestBody',
    {
    'group_type': "GroupsCancelMembershipRequestBodyGroupType",
    'request_id': NotRequired["str"],
    },
)

type GroupsCancelMembershipRequestBodyGroupType = Literal['CLUB', 'COMMUNITY']

GroupsCreateClubBody = TypedDict(
    'GroupsCreateClubBody',
    {
    'force': NotRequired["bool"],
    },
)

GroupsDeclineGroupInvitationBody = TypedDict(
    'GroupsDeclineGroupInvitationBody',
    {
    'group_type': "GroupsDeclineGroupInvitationBodyGroupType",
    'request_id': "str",
    },
)

type GroupsDeclineGroupInvitationBodyGroupType = Literal['CLUB', 'COMMUNITY']

type GroupsDeleteGroupGroupType = Literal['CLUB', 'COMMUNITY']

GroupsGetClubDraftResponse = TypedDict(
    'GroupsGetClubDraftResponse',
    {
    'wizard_state': NotRequired["GroupsGetClubDraftResponseWizardState"],
    'club_search_improvements_enabled': NotRequired["bool"],
    },
)

GroupsGetClubDraftResponseWizardState = TypedDict(
    'GroupsGetClubDraftResponseWizardState',
    {
    'version': NotRequired["int"],
    'basics': NotRequired["GroupsGetClubDraftResponseWizardStateBasics"],
    'logo': NotRequired["GroupsGetClubDraftResponseWizardStateLogo"],
    'max_reached_step': NotRequired["str"],
    },
)

GroupsGetClubDraftResponseWizardStateBasics = TypedDict(
    'GroupsGetClubDraftResponseWizardStateBasics',
    {
    'name': NotRequired["str"],
    'tag': NotRequired["str"],
    'description': NotRequired["str"],
    'access': NotRequired["str"],
    'country': NotRequired["str"],
    'recruiting': NotRequired["bool"],
    'focus': NotRequired["str"],
    'wkg': NotRequired["str"],
    'riding_time': NotRequired["str"],
    },
)

GroupsGetClubDraftResponseWizardStateLogo = TypedDict(
    'GroupsGetClubDraftResponseWizardStateLogo',
    {
    'logo_url': NotRequired["Any"],
    'temporary_logo_upload_uid': NotRequired["Any"],
    },
)

GroupsGetClubLeaderboardResponse = TypedDict(
    'GroupsGetClubLeaderboardResponse',
    {
    'entries': NotRequired["list[ClubLeaderboardEntry]"],
    'sort_by': NotRequired["str"],
    },
)

GroupsGetClubResponse = TypedDict(
    'GroupsGetClubResponse',
    {
    'club': NotRequired["Group"],
    'permissions': NotRequired["GroupMembership"],
    'pending_invitation': NotRequired["Any"],
    'pending_join_request': NotRequired["Any"],
    'join_conflict': NotRequired["Any"],
    'club_points': NotRequired["float"],
    'join_requests_count': NotRequired["int"],
    'club_profile_enabled': NotRequired["bool"],
    'posts': NotRequired["list[GroupPost]"],
    'pinned_post': NotRequired["Any"],
    'highlighted_post_id': NotRequired["Any"],
    'highlighted_comment_id': NotRequired["Any"],
    'cursors': NotRequired["GroupsGetClubResponseCursors"],
    'user_avatar': NotRequired["Any"],
    'locale': NotRequired["str"],
    'leaderboard_promise': NotRequired["GroupsGetClubResponseLeaderboardPromise"],
    'members_promise': NotRequired["GroupsGetClubResponseMembersPromise"],
    'club_challenge_promise': NotRequired["Any"],
    },
)

GroupsGetClubResponseCursors = TypedDict(
    'GroupsGetClubResponseCursors',
    {
    'next': NotRequired["str"],
    'previous': NotRequired["Any"],
    },
)

GroupsGetClubResponseLeaderboardPromise = TypedDict(
    'GroupsGetClubResponseLeaderboardPromise',
    {
    'entries': NotRequired["list[RiderSummary]"],
    },
)

GroupsGetClubResponseMembersPromise = TypedDict(
    'GroupsGetClubResponseMembersPromise',
    {
    'active_members': NotRequired["list[Any]"],
    'other_members': NotRequired["list[RiderSummary]"],
    },
)

GroupsGetCommunityDraftResponse = TypedDict(
    'GroupsGetCommunityDraftResponse',
    {
    'wizard_state': NotRequired["GroupsGetCommunityDraftResponseWizardState"],
    },
)

GroupsGetCommunityDraftResponseWizardState = TypedDict(
    'GroupsGetCommunityDraftResponseWizardState',
    {
    'version': NotRequired["int"],
    'basics': NotRequired["GroupsGetCommunityDraftResponseWizardStateBasics"],
    'images': NotRequired["GroupsGetCommunityDraftResponseWizardStateImages"],
    'max_reached_step': NotRequired["str"],
    },
)

GroupsGetCommunityDraftResponseWizardStateBasics = TypedDict(
    'GroupsGetCommunityDraftResponseWizardStateBasics',
    {
    'name': NotRequired["str"],
    'description': NotRequired["str"],
    'feed_settings': NotRequired["str"],
    },
)

GroupsGetCommunityDraftResponseWizardStateImages = TypedDict(
    'GroupsGetCommunityDraftResponseWizardStateImages',
    {
    'logo_url': NotRequired["Any"],
    'temporary_logo_upload_uid': NotRequired["Any"],
    'cover_image_url': NotRequired["Any"],
    'temporary_cover_image_upload_uid': NotRequired["Any"],
    },
)

GroupsGetCommunityResponse = TypedDict(
    'GroupsGetCommunityResponse',
    {
    'community': NotRequired["Group"],
    'permissions': NotRequired["GroupMembership"],
    'pending_invitation': NotRequired["Any"],
    'pending_join_request': NotRequired["Any"],
    'posts': NotRequired["list[GroupPost]"],
    'pinned_post': NotRequired["GroupPost"],
    'highlighted_post_id': NotRequired["Any"],
    'highlighted_comment_id': NotRequired["Any"],
    'cursors': NotRequired["GroupsGetCommunityResponseCursors"],
    'user_avatar': NotRequired["Any"],
    'locale': NotRequired["str"],
    'members_promise': NotRequired["GroupsGetCommunityResponseMembersPromise"],
    },
)

GroupsGetCommunityResponseCursors = TypedDict(
    'GroupsGetCommunityResponseCursors',
    {
    'next': NotRequired["Any"],
    'previous': NotRequired["Any"],
    },
)

GroupsGetCommunityResponseMembersPromise = TypedDict(
    'GroupsGetCommunityResponseMembersPromise',
    {
    'active_members': NotRequired["list[RiderSummary]"],
    'other_members': NotRequired["list[RiderSummary]"],
    },
)

GroupsGetMembershipConflictResponse = TypedDict(
    'GroupsGetMembershipConflictResponse',
    {
    'conflict': NotRequired["Any"],
    },
)

GroupsGetSocialHomeResponse = TypedDict(
    'GroupsGetSocialHomeResponse',
    {
    'user_active_groups_promise': NotRequired["list[Any]"],
    'clubs_promise': NotRequired["list[Group]"],
    'communities_promise': NotRequired["list[Group]"],
    'wallet_balance': NotRequired["float"],
    'club_creation_cost': NotRequired["float"],
    'community_creation_cost': NotRequired["float"],
    'owned_club_id': NotRequired["Any"],
    'is_club_member': NotRequired["bool"],
    'club_profile_enabled': NotRequired["bool"],
    'club_challenge': NotRequired["ClubChallengeSummary"],
    },
)

GroupsJoinGroupBody = TypedDict(
    'GroupsJoinGroupBody',
    {
    'group_type': "GroupsJoinGroupBodyGroupType",
    'force_join': NotRequired["bool"],
    },
)

type GroupsJoinGroupBodyGroupType = Literal['CLUB', 'COMMUNITY']

GroupsLeaveGroupBody = TypedDict(
    'GroupsLeaveGroupBody',
    {
    'group_type': "GroupsLeaveGroupBodyGroupType",
    },
)

type GroupsLeaveGroupBodyGroupType = Literal['CLUB', 'COMMUNITY']

GroupsListClubMembersResponse = TypedDict(
    'GroupsListClubMembersResponse',
    {
    'members': NotRequired["list[GroupMember]"],
    'join_requests': NotRequired["list[Any]"],
    },
)

GroupsListCommunityMembersResponse = TypedDict(
    'GroupsListCommunityMembersResponse',
    {
    'members': NotRequired["list[GroupMember]"],
    'total': NotRequired["int"],
    'offset': NotRequired["int"],
    'join_requests': NotRequired["list[Any]"],
    'blocked_members': NotRequired["list[Any]"],
    },
)

GroupsReportGroupBody = TypedDict(
    'GroupsReportGroupBody',
    {
    'reason': "str",
    },
)

GroupsRequestMembershipBody = TypedDict(
    'GroupsRequestMembershipBody',
    {
    'group_type': "GroupsRequestMembershipBodyGroupType",
    'force_join': NotRequired["bool"],
    },
)

type GroupsRequestMembershipBodyGroupType = Literal['CLUB', 'COMMUNITY']

GroupsRespondToJoinRequestBody = TypedDict(
    'GroupsRespondToJoinRequestBody',
    {
    'intent': "GroupsRespondToJoinRequestBodyIntent",
    'notification_id': NotRequired["str"],
    },
)

type GroupsRespondToJoinRequestBodyIntent = Literal['accept-join-request', 'decline-join-request']

GroupsSaveClubDraftBody = TypedDict(
    'GroupsSaveClubDraftBody',
    {
    'name': "str",
    'tag': "str",
    'description': "str",
    'access': "GroupsSaveClubDraftBodyAccess",
    'country': NotRequired["str"],
    'recruiting': NotRequired["bool"],
    'focus': NotRequired["str"],
    'wkg': NotRequired["str"],
    'riding_time': NotRequired["str"],
    },
)

type GroupsSaveClubDraftBodyAccess = Literal['open', 'approval_required', 'invite_only']

GroupsSaveCommunityDraftBody = TypedDict(
    'GroupsSaveCommunityDraftBody',
    {
    'name': "str",
    'description': "str",
    'feed_settings': NotRequired["str"],
    },
)

GroupsSearchClubsResponse = TypedDict(
    'GroupsSearchClubsResponse',
    {
    'groups': NotRequired["list[Group]"],
    'total': NotRequired["int"],
    'search': NotRequired["str"],
    'offset': NotRequired["int"],
    'club_search_improvements_enabled': NotRequired["bool"],
    },
)

GroupsSearchCommunitiesResponse = TypedDict(
    'GroupsSearchCommunitiesResponse',
    {
    'groups': NotRequired["list[Group]"],
    'total': NotRequired["int"],
    'search': NotRequired["str"],
    'offset': NotRequired["int"],
    'joined_community_ids': NotRequired["list[Any]"],
    },
)

GroupsSetClubLogoBody = TypedDict(
    'GroupsSetClubLogoBody',
    {
    'image': "FileContent",
    },
)

GroupsSetClubMemberRoleBody = TypedDict(
    'GroupsSetClubMemberRoleBody',
    {
    'role': "GroupsSetClubMemberRoleBodyRole",
    },
)

type GroupsSetClubMemberRoleBodyRole = Literal['ADMIN', 'MEMBER']

GroupsSetCommunityCoverBody = TypedDict(
    'GroupsSetCommunityCoverBody',
    {
    'cover_image': "FileContent",
    },
)

GroupsSetCommunityLogoBody = TypedDict(
    'GroupsSetCommunityLogoBody',
    {
    'logo': "FileContent",
    },
)

GroupsSetCommunityMemberRoleBody = TypedDict(
    'GroupsSetCommunityMemberRoleBody',
    {
    'role': "GroupsSetCommunityMemberRoleBodyRole",
    },
)

type GroupsSetCommunityMemberRoleBodyRole = Literal['ADMIN', 'MEMBER']

GroupsTransferOwnershipBody = TypedDict(
    'GroupsTransferOwnershipBody',
    {
    'new_owner_id': "str",
    'redirect_to': NotRequired["str"],
    },
)

GroupsUpdateClubBody = TypedDict(
    'GroupsUpdateClubBody',
    {
    'name': "str",
    'tag': "str",
    'description': "str",
    'access': "GroupsUpdateClubBodyAccess",
    'country': NotRequired["str"],
    'recruiting': NotRequired["bool"],
    'focus': NotRequired["str"],
    'wkg': NotRequired["str"],
    'riding_time': NotRequired["str"],
    },
)

type GroupsUpdateClubBodyAccess = Literal['open', 'approval_required', 'invite_only']

GroupsUpdateCommunityBody = TypedDict(
    'GroupsUpdateCommunityBody',
    {
    'name': "str",
    'description': "str",
    'feed_settings': NotRequired["str"],
    },
)

Leaderboard = TypedDict(
    'Leaderboard',
    {
    'results': NotRequired["list[LeaderboardEntry]"],
    'user_result': NotRequired["LeaderboardEntry | None"],
    'total': NotRequired["int"],
    },
)

LeaderboardEntry = TypedDict(
    'LeaderboardEntry',
    {
    'sex': NotRequired["str"],
    'age_group': NotRequired["str"],
    'activity_id': NotRequired["str"],
    'time_seconds': NotRequired["float"],
    'drafting_used': NotRequired["bool"],
    'avg_wkg': NotRequired["float"],
    'avg_speed_ms': NotRequired["float"],
    'trainer': NotRequired["str | None"],
    'activity_start_date': NotRequired["str"],
    'position': NotRequired["int"],
    'time_diff_first_seconds': NotRequired["float"],
    'is_friend': NotRequired["bool"],
    'avatar_url': NotRequired["str | None"],
    'country_code': NotRequired["str"],
    'firebase_uid': NotRequired["str"],
    'username': NotRequired["str"],
    'is_current_user': NotRequired["bool"],
    'club': NotRequired["GroupBadge | None"],
    'time_in_seconds': NotRequired["float"],
    'time_seconds_sum': NotRequired["float"],
    'completed_at': NotRequired["str"],
    'route_times': NotRequired["dict[str, float]"],
    },
)

LongTermChallenge = TypedDict(
    'LongTermChallenge',
    {
    'id': NotRequired["str"],
    'link_to': NotRequired["str"],
    'type': NotRequired["str"],
    'start_date_utc': NotRequired["str"],
    'end_date_utc': NotRequired["str"],
    'registered_users_count': NotRequired["int"],
    'joined': NotRequired["bool"],
    'completed': NotRequired["bool"],
    'stages': NotRequired["list[LongTermChallengeStagesItem]"],
    'content': NotRequired["LongTermChallengeContent"],
    },
)

LongTermChallengeContent = TypedDict(
    'LongTermChallengeContent',
    {
    'title': NotRequired["str"],
    'description': NotRequired["str"],
    'long_description': NotRequired["str"],
    'detail_description': NotRequired["str"],
    'image_url': NotRequired["str"],
    'completed_stage_badge': NotRequired["str"],
    'long_term_challenge_stages': NotRequired["list[LongTermChallengeContentLongTermChallengeStagesItem]"],
    },
)

LongTermChallengeContentLongTermChallengeStagesItem = TypedDict(
    'LongTermChallengeContentLongTermChallengeStagesItem',
    {
    'relative_badge_position_x': NotRequired["float"],
    'relative_badge_position_y': NotRequired["float"],
    'badge_url': NotRequired["str"],
    'completed_badge_url': NotRequired["str"],
    },
)

LongTermChallengeStagesItem = TypedDict(
    'LongTermChallengeStagesItem',
    {
    'id': NotRequired["str"],
    'task': NotRequired["RouteSummary"],
    'unlock_date_utc': NotRequired["str"],
    'is_unlocked': NotRequired["bool"],
    'completed': NotRequired["bool"],
    },
)

MetricRange = TypedDict(
    'MetricRange',
    {
    'min': NotRequired["float"],
    'max': NotRequired["float"],
    'avg': NotRequired["float"],
    },
)

Notification = TypedDict(
    'Notification',
    {
    'id': NotRequired["str"],
    'status': NotRequired["str"],
    'user_impression': NotRequired["Any"],
    'created_at': NotRequired["str"],
    'entity_id': NotRequired["str"],
    'type': NotRequired["str"],
    'notification_center': NotRequired["NotificationNotificationCenter"],
    },
)

NotificationAction = TypedDict(
    'NotificationAction',
    {
    'text': NotRequired["str"],
    'type': NotRequired["str"],
    'on_press_text': NotRequired["str"],
    'app_action_url': NotRequired["str"],
    },
)

NotificationNotificationCenter = TypedDict(
    'NotificationNotificationCenter',
    {
    'message': NotRequired["str"],
    'image_url': NotRequired["str"],
    'teaser': NotRequired["NotificationNotificationCenterTeaser"],
    'actions': NotRequired["list[NotificationAction]"],
    'custom_payload': NotRequired["NotificationNotificationCenterCustomPayload"],
    },
)

NotificationNotificationCenterCustomPayload = TypedDict(
    'NotificationNotificationCenterCustomPayload',
    {
    'event_session_id': NotRequired["str"],
    'from_firebase_uid': NotRequired["str"],
    'invitation_id': NotRequired["str"],
    },
)

NotificationNotificationCenterTeaser = TypedDict(
    'NotificationNotificationCenterTeaser',
    {
    'title': NotRequired["str"],
    'image_url': NotRequired["str"],
    'actions': NotRequired["list[NotificationNotificationCenterTeaserActionsItem]"],
    },
)

NotificationNotificationCenterTeaserActionsItem = TypedDict(
    'NotificationNotificationCenterTeaserActionsItem',
    {
    'text': NotRequired["str"],
    'type': NotRequired["Any"],
    'web_action_url': NotRequired["str"],
    'app_action_url': NotRequired["str"],
    },
)

PeriodStatistics = TypedDict(
    'PeriodStatistics',
    {
    'activities_completed': NotRequired["float"],
    'ascended_meters': NotRequired["float"],
    'avg_power_watts': NotRequired["float"],
    'avg_speed_ms': NotRequired["float"],
    'completed_challenges': NotRequired["float"],
    'completed_races': NotRequired["float"],
    'completed_unique_routes': NotRequired["float"],
    'completed_workouts': NotRequired["float"],
    'days_active': NotRequired["float"],
    'distance_meters': NotRequired["float"],
    'duration_seconds': NotRequired["float"],
    'energy_kilocalories': NotRequired["float"],
    'energy_kilojoules': NotRequired["float"],
    'highest_total_ascent': NotRequired["PeriodStatisticsHighestTotalAscent"],
    'longest_distance': NotRequired["PeriodStatisticsLongestDistance"],
    'top_countries': NotRequired["list[PeriodStatisticsTopCountriesItem]"],
    'top_routes': NotRequired["list[PeriodStatisticsTopRoutesItem]"],
    'visited_countries': NotRequired["float"],
    'workouts_duration_seconds': NotRequired["float"],
    },
)

PeriodStatisticsHighestTotalAscent = TypedDict(
    'PeriodStatisticsHighestTotalAscent',
    {
    'activity_id': NotRequired["str"],
    'meters': NotRequired["float"],
    },
)

PeriodStatisticsLongestDistance = TypedDict(
    'PeriodStatisticsLongestDistance',
    {
    'activity_id': NotRequired["str"],
    'meters': NotRequired["float"],
    },
)

PeriodStatisticsTopCountriesItem = TypedDict(
    'PeriodStatisticsTopCountriesItem',
    {
    'code_iso': NotRequired["str"],
    'times_visited': NotRequired["float"],
    },
)

PeriodStatisticsTopRoutesItem = TypedDict(
    'PeriodStatisticsTopRoutesItem',
    {
    'id': NotRequired["float"],
    'times_ridden': NotRequired["float"],
    },
)

Poll = TypedDict(
    'Poll',
    {
    'id': NotRequired["str"],
    'document_id': NotRequired["str"],
    'title': NotRequired["str"],
    'description': NotRequired["str"],
    'development_status': NotRequired["str | None"],
    'starts_at': NotRequired["str"],
    'ends_at': NotRequired["str"],
    'feed_image': NotRequired["str"],
    'option_a': NotRequired["PollOption"],
    'option_b': NotRequired["PollOption"],
    'vote_count': NotRequired["int"],
    },
)

PollOption = TypedDict(
    'PollOption',
    {
    'option_id': NotRequired["str"],
    'title': NotRequired["str"],
    'description': NotRequired["str"],
    'vote_count': NotRequired["int"],
    'image': NotRequired["str"],
    'video': NotRequired["Any"],
    },
)

PostComment = TypedDict(
    'PostComment',
    {
    'id': NotRequired["str"],
    'author': NotRequired["Rider"],
    'content': NotRequired["str"],
    'created_at': NotRequired["str"],
    'updated_at': NotRequired["str"],
    },
)

PostsCreateCommentBody = TypedDict(
    'PostsCreateCommentBody',
    {
    'content': "str",
    },
)

PostsCreatePostBody = TypedDict(
    'PostsCreatePostBody',
    {
    'content': "str",
    },
)

PostsListCommentsResponse = TypedDict(
    'PostsListCommentsResponse',
    {
    'comments': NotRequired["list[Any]"],
    'cursors': NotRequired["PostsListCommentsResponseCursors"],
    'total': NotRequired["int"],
    },
)

PostsListCommentsResponseCursors = TypedDict(
    'PostsListCommentsResponseCursors',
    {
    'next': NotRequired["Any"],
    'previous': NotRequired["Any"],
    },
)

PostsReportCommentBody = TypedDict(
    'PostsReportCommentBody',
    {
    'reason': "str",
    },
)

PostsReportPostBody = TypedDict(
    'PostsReportPostBody',
    {
    'reason': "str",
    },
)

ProfileGetAchievementsResponse = TypedDict(
    'ProfileGetAchievementsResponse',
    {
    'achievements': NotRequired["ProfileGetAchievementsResponseAchievements"],
    'completed_challenges': NotRequired["list[ChallengeSummary]"],
    'totals': NotRequired["ProfileGetAchievementsResponseTotals"],
    },
)

ProfileGetAchievementsResponseAchievements = TypedDict(
    'ProfileGetAchievementsResponseAchievements',
    {
    'workouts_achievements': NotRequired["list[Achievement]"],
    'distance_achievements': NotRequired["list[Achievement]"],
    'elevation_achievements': NotRequired["list[Achievement]"],
    'kcal_achievements': NotRequired["list[Achievement]"],
    'time_achievements': NotRequired["list[Achievement]"],
    'outdoor_distance_achievements': NotRequired["list[Achievement]"],
    'countries_achievements': NotRequired["list[Achievement]"],
    },
)

ProfileGetAchievementsResponseTotals = TypedDict(
    'ProfileGetAchievementsResponseTotals',
    {
    'indoor_total': NotRequired["float"],
    'indoor_completed': NotRequired["float"],
    'outdoor_total': NotRequired["float"],
    'outdoor_completed': NotRequired["float"],
    },
)

ProfileGetCareerResponse = TypedDict(
    'ProfileGetCareerResponse',
    {
    'career_comparison': NotRequired["ProfileGetCareerResponseCareerComparison"],
    },
)

ProfileGetCareerResponseCareerComparison = TypedDict(
    'ProfileGetCareerResponseCareerComparison',
    {
    'levels': NotRequired["list[float]"],
    'percentile': NotRequired["list[float]"],
    },
)

ProfileGetOverviewResponse = TypedDict(
    'ProfileGetOverviewResponse',
    {
    'statistics_promise': NotRequired["ProfileGetOverviewResponseStatisticsPromise"],
    'outdoor_activities': NotRequired["list[Any]"],
    'activities': NotRequired["list[ActivitySummary]"],
    'uid': NotRequired["str"],
    'username': NotRequired["str"],
    },
)

ProfileGetOverviewResponseStatisticsPromise = TypedDict(
    'ProfileGetOverviewResponseStatisticsPromise',
    {
    'yearly': NotRequired["list[ProfileGetOverviewResponseStatisticsPromiseYearlyItem]"],
    'monthly': NotRequired["list[ProfileGetOverviewResponseStatisticsPromiseMonthlyItem]"],
    },
)

ProfileGetOverviewResponseStatisticsPromiseMonthlyItem = TypedDict(
    'ProfileGetOverviewResponseStatisticsPromiseMonthlyItem',
    {
    'type': NotRequired["str"],
    'value': NotRequired["float"],
    },
)

ProfileGetOverviewResponseStatisticsPromiseYearlyItem = TypedDict(
    'ProfileGetOverviewResponseStatisticsPromiseYearlyItem',
    {
    'type': NotRequired["str"],
    'value': NotRequired["float"],
    },
)

ProfileGetRiderOverviewResponse = TypedDict(
    'ProfileGetRiderOverviewResponse',
    {
    'statistics_promise': NotRequired["ProfileGetRiderOverviewResponseStatisticsPromise"],
    'outdoor_activities': NotRequired["list[Any]"],
    'activities': NotRequired["list[ActivitySummary]"],
    'uid': NotRequired["str"],
    'username': NotRequired["str"],
    },
)

ProfileGetRiderOverviewResponseStatisticsPromise = TypedDict(
    'ProfileGetRiderOverviewResponseStatisticsPromise',
    {
    'yearly': NotRequired["list[ProfileGetRiderOverviewResponseStatisticsPromiseYearlyItem]"],
    'monthly': NotRequired["list[ProfileGetRiderOverviewResponseStatisticsPromiseMonthlyItem]"],
    },
)

ProfileGetRiderOverviewResponseStatisticsPromiseMonthlyItem = TypedDict(
    'ProfileGetRiderOverviewResponseStatisticsPromiseMonthlyItem',
    {
    'type': NotRequired["str"],
    'value': NotRequired["float"],
    },
)

ProfileGetRiderOverviewResponseStatisticsPromiseYearlyItem = TypedDict(
    'ProfileGetRiderOverviewResponseStatisticsPromiseYearlyItem',
    {
    'type': NotRequired["str"],
    'value': NotRequired["float"],
    },
)

ProfileGetRiderSocialResponse = TypedDict(
    'ProfileGetRiderSocialResponse',
    {
    'groups_promise': NotRequired["ProfileGetRiderSocialResponseGroupsPromise"],
    'online_members_count_promise': NotRequired["Any"],
    'friends_promise': NotRequired["ProfileGetRiderSocialResponseFriendsPromise"],
    'is_own_profile': NotRequired["bool"],
    'club_profile_enabled': NotRequired["bool"],
    },
)

ProfileGetRiderSocialResponseFriendsPromise = TypedDict(
    'ProfileGetRiderSocialResponseFriendsPromise',
    {
    'data': NotRequired["list[Rider]"],
    'total': NotRequired["int"],
    },
)

ProfileGetRiderSocialResponseGroupsPromise = TypedDict(
    'ProfileGetRiderSocialResponseGroupsPromise',
    {
    'club': NotRequired["Any"],
    'communities': NotRequired["list[Group]"],
    },
)

ProfileGetSocialResponse = TypedDict(
    'ProfileGetSocialResponse',
    {
    'groups_promise': NotRequired["ProfileGetSocialResponseGroupsPromise"],
    'online_members_count_promise': NotRequired["Any"],
    'friends_promise': NotRequired["ProfileGetSocialResponseFriendsPromise"],
    'is_own_profile': NotRequired["bool"],
    'club_profile_enabled': NotRequired["bool"],
    },
)

ProfileGetSocialResponseFriendsPromise = TypedDict(
    'ProfileGetSocialResponseFriendsPromise',
    {
    'data': NotRequired["list[Rider]"],
    'total': NotRequired["int"],
    },
)

ProfileGetSocialResponseGroupsPromise = TypedDict(
    'ProfileGetSocialResponseGroupsPromise',
    {
    'club': NotRequired["Any"],
    'communities': NotRequired["list[Group]"],
    },
)

ProfileGetTrophiesResponse = TypedDict(
    'ProfileGetTrophiesResponse',
    {
    'trophies_data': NotRequired["ProfileGetTrophiesResponseTrophiesData"],
    },
)

ProfileGetTrophiesResponseTrophiesData = TypedDict(
    'ProfileGetTrophiesResponseTrophiesData',
    {
    'trophies': NotRequired["list[Trophy]"],
    'total_count': NotRequired["int"],
    },
)

ProfileGetYearInReviewResponse = TypedDict(
    'ProfileGetYearInReviewResponse',
    {
    'preferences': NotRequired["ProfileGetYearInReviewResponsePreferences"],
    'statistics': NotRequired["ProfileGetYearInReviewResponseStatistics"],
    'final_card': NotRequired["ProfileGetYearInReviewResponseFinalCard"],
    'invite': NotRequired["ProfileGetYearInReviewResponseInvite"],
    },
)

ProfileGetYearInReviewResponseFinalCard = TypedDict(
    'ProfileGetYearInReviewResponseFinalCard',
    {
    'summary': NotRequired["ProfileGetYearInReviewResponseFinalCardSummary"],
    'share_cards': NotRequired["list[ProfileGetYearInReviewResponseFinalCardShareCardsItem]"],
    'timezone': NotRequired["str"],
    'media_base_url': NotRequired["str"],
    'ride_href': NotRequired["str"],
    },
)

ProfileGetYearInReviewResponseFinalCardShareCardsItem = TypedDict(
    'ProfileGetYearInReviewResponseFinalCardShareCardsItem',
    {
    'key': NotRequired["str"],
    'values': NotRequired["ProfileGetYearInReviewResponseFinalCardShareCardsItemValues"],
    },
)

ProfileGetYearInReviewResponseFinalCardShareCardsItemValues = TypedDict(
    'ProfileGetYearInReviewResponseFinalCardShareCardsItemValues',
    {
    'hours': NotRequired["float"],
    'rides': NotRequired["float"],
    'podiums': NotRequired["float"],
    },
)

ProfileGetYearInReviewResponseFinalCardSummary = TypedDict(
    'ProfileGetYearInReviewResponseFinalCardSummary',
    {
    'year': NotRequired["int"],
    'best': NotRequired["ProfileGetYearInReviewResponseFinalCardSummaryBest"],
    'others': NotRequired["list[ProfileGetYearInReviewResponseFinalCardSummaryOthersItem]"],
    'group': NotRequired["str"],
    },
)

ProfileGetYearInReviewResponseFinalCardSummaryBest = TypedDict(
    'ProfileGetYearInReviewResponseFinalCardSummaryBest',
    {
    'metric': NotRequired["str"],
    'value': NotRequired["float"],
    'top_percent': NotRequired["float"],
    },
)

ProfileGetYearInReviewResponseFinalCardSummaryOthersItem = TypedDict(
    'ProfileGetYearInReviewResponseFinalCardSummaryOthersItem',
    {
    'metric': NotRequired["str"],
    'value': NotRequired["float"],
    'top_percent': NotRequired["float"],
    },
)

ProfileGetYearInReviewResponseInvite = TypedDict(
    'ProfileGetYearInReviewResponseInvite',
    {
    'link': NotRequired["str"],
    'reward': NotRequired["str"],
    'credits_plan_owner': NotRequired["bool"],
    },
)

ProfileGetYearInReviewResponsePreferences = TypedDict(
    'ProfileGetYearInReviewResponsePreferences',
    {
    'units': NotRequired["str"],
    'timezone': NotRequired["str"],
    },
)

ProfileGetYearInReviewResponseStatistics = TypedDict(
    'ProfileGetYearInReviewResponseStatistics',
    {
    'year': NotRequired["int"],
    'current_year': NotRequired["PeriodStatistics"],
    'previous_year': NotRequired["Any"],
    'active_days': NotRequired["ProfileGetYearInReviewResponseStatisticsActiveDays"],
    'longest_ride': NotRequired["ProfileGetYearInReviewResponseStatisticsLongestRide"],
    'highest_ascent': NotRequired["ProfileGetYearInReviewResponseStatisticsHighestAscent"],
    'favorite_route': NotRequired["RouteSummary"],
    },
)

ProfileGetYearInReviewResponseStatisticsActiveDays = TypedDict(
    'ProfileGetYearInReviewResponseStatisticsActiveDays',
    {
    'indoor': NotRequired["list[float]"],
    'outdoor': NotRequired["list[float]"],
    'all': NotRequired["list[float]"],
    },
)

ProfileGetYearInReviewResponseStatisticsHighestAscent = TypedDict(
    'ProfileGetYearInReviewResponseStatisticsHighestAscent',
    {
    'activity': NotRequired["ActivityTotals"],
    'route': NotRequired["RouteSummary"],
    },
)

ProfileGetYearInReviewResponseStatisticsLongestRide = TypedDict(
    'ProfileGetYearInReviewResponseStatisticsLongestRide',
    {
    'activity': NotRequired["ActivityTotals"],
    'route': NotRequired["RouteSummary"],
    },
)

ProfileListTrophiesResponse = TypedDict(
    'ProfileListTrophiesResponse',
    {
    'trophies_data': NotRequired["ProfileListTrophiesResponseTrophiesData"],
    },
)

ProfileListTrophiesResponseTrophiesData = TypedDict(
    'ProfileListTrophiesResponseTrophiesData',
    {
    'trophies': NotRequired["list[Trophy]"],
    'total_count': NotRequired["int"],
    },
)

ProviderCollection = TypedDict(
    'ProviderCollection',
    {
    'slug': NotRequired["str"],
    'name': NotRequired["str"],
    'description': NotRequired["str"],
    'collection_type': NotRequired["str"],
    'is_editable': NotRequired["bool"],
    'items_count': NotRequired["int"],
    'picture_url': NotRequired["str"],
    'provider_slug': NotRequired["str"],
    'is_provider_collection': NotRequired["bool"],
    'is_connected': NotRequired["bool"],
    },
)

RecommendedRoute = TypedDict(
    'RecommendedRoute',
    {
    'id': NotRequired["str"],
    'name': NotRequired["str"],
    'thumbnail': NotRequired["str"],
    },
)

RewardsRedeemOfferBody = TypedDict(
    'RewardsRedeemOfferBody',
    {
    'price': "float",
    },
)

Rider = TypedDict(
    'Rider',
    {
    'firebase_uid': NotRequired["str"],
    'username': NotRequired["str"],
    'first_name': NotRequired["str | None"],
    'last_name': NotRequired["str | None"],
    'gender': NotRequired["str"],
    'country_code': NotRequired["str"],
    'avatar': NotRequired["str | None"],
    'career_badge_url': NotRequired["str"],
    'age_group': NotRequired["str"],
    'is_private': NotRequired["bool"],
    'status': NotRequired["Any"],
    'ftp': NotRequired["int"],
    'weight_kg': NotRequired["float"],
    'max_hr': NotRequired["float"],
    'zones': NotRequired["RiderZones"],
    'club': NotRequired["GroupBadge | None"],
    },
)

RiderStatus = TypedDict(
    'RiderStatus',
    {
    'entity_id': NotRequired["str"],
    'value': NotRequired["str"],
    'activity_date': NotRequired["str"],
    },
)

RiderSummary = TypedDict(
    'RiderSummary',
    {
    'user_id': NotRequired["str"],
    'firebase_uid': NotRequired["str"],
    'username': NotRequired["str"],
    'avatar': NotRequired["str | None"],
    'distance_meters': NotRequired["float"],
    'status': NotRequired["str"],
    },
)

RiderZones = TypedDict(
    'RiderZones',
    {
    'hr': NotRequired["list[float]"],
    'pwr': NotRequired["list[float]"],
    },
)

RouteCollection = TypedDict(
    'RouteCollection',
    {
    'slug': NotRequired["str"],
    'name': NotRequired["str"],
    'picture_url': NotRequired["str"],
    'collection_type': NotRequired["str"],
    'is_editable': NotRequired["bool"],
    'items_count': NotRequired["int"],
    'routes': NotRequired["list[RouteSummary]"],
    },
)

RouteDetail = TypedDict(
    'RouteDetail',
    {
    'id': NotRequired["str"],
    'name': NotRequired["str"],
    'coins_for_completion': NotRequired["int"],
    'content_source': NotRequired["str"],
    'rating': NotRequired["float"],
    'tags': NotRequired["list[str]"],
    'accessibility': NotRequired["str"],
    'completed_distance_meters': NotRequired["float"],
    'simplified_geometry': NotRequired["list[RoutePoint]"],
    'geometry_json_url': NotRequired["str"],
    'distance_in_meters': NotRequired["float"],
    'elevation_in_meters': NotRequired["float"],
    'estimated_time': NotRequired["float"],
    'online_count': NotRequired["int"],
    'max_video_quality_flag': NotRequired["str"],
    'country_code_iso': NotRequired["str"],
    'supports_augmented_reality': NotRequired["bool"],
    'bg_image': NotRequired["str"],
    'thumb': NotRequired["str"],
    'flags': NotRequired["list[str]"],
    'favorite': NotRequired["bool"],
    'branding_images': NotRequired["list[Any]"],
    'is_video_route': NotRequired["bool"],
    'description': NotRequired["str"],
    'created_display': NotRequired["str"],
    'published_display': NotRequired["str"],
    'ratings_count': NotRequired["int"],
    'created_by_username': NotRequired["str"],
    'video_preview': NotRequired["str"],
    'max_slope_in_degrees': NotRequired["float"],
    'average_slope_in_degrees': NotRequired["float"],
    'max_video_quality': NotRequired["float"],
    'created_by': NotRequired["Rider"],
    'segments': NotRequired["list[Segment]"],
    'climbs': NotRequired["list[Segment]"],
    },
)

RoutePass = TypedDict(
    'RoutePass',
    {
    'activity_id': NotRequired["str"],
    'activity_started': NotRequired["str"],
    'firebase_uid': NotRequired["str"],
    'username': NotRequired["str"],
    'user_country': NotRequired["str"],
    'duration': NotRequired["float"],
    'avg_wkg': NotRequired["float"],
    'trainer_name': NotRequired["str"],
    'activity_started_display': NotRequired["str"],
    'position': NotRequired["int"],
    'is_my_pass': NotRequired["bool"],
    'is_my_friend_pass': NotRequired["bool"],
    'activity_started_utc': NotRequired["str"],
    'elapsed_time_seconds': NotRequired["float"],
    'avg_speed_ms': NotRequired["float"],
    'heart_rate_bpm': NotRequired["Any"],
    },
)

RoutePoint = TypedDict(
    'RoutePoint',
    {
    'latitude': NotRequired["float"],
    'longitude': NotRequired["float"],
    'distance': NotRequired["float"],
    'altitude': NotRequired["float"],
    'slope': NotRequired["float"],
    },
)

RouteSummary = TypedDict(
    'RouteSummary',
    {
    'id': NotRequired["str"],
    'name': NotRequired["str"],
    'coins_for_completion': NotRequired["int"],
    'content_source': NotRequired["str"],
    'rating': NotRequired["float"],
    'tags': NotRequired["list[str]"],
    'accessibility': NotRequired["str"],
    'completed_distance_meters': NotRequired["float"],
    'simplified_geometry': NotRequired["list[RoutePoint]"],
    'geometry_json_url': NotRequired["str"],
    'distance_in_meters': NotRequired["float"],
    'elevation_in_meters': NotRequired["float"],
    'estimated_time': NotRequired["float"],
    'online_count': NotRequired["int"],
    'max_video_quality_flag': NotRequired["str"],
    'country_code_iso': NotRequired["str"],
    'supports_augmented_reality': NotRequired["bool"],
    'bg_image': NotRequired["str"],
    'thumb': NotRequired["str"],
    'flags': NotRequired["list[str]"],
    'favorite': NotRequired["bool"],
    'branding_images': NotRequired["list[str]"],
    'bounding_box': NotRequired["RouteSummaryBoundingBox"],
    'start_point': NotRequired["RouteSummaryStartPoint"],
    'end_point': NotRequired["RouteSummaryEndPoint"],
    },
)

RouteSummaryBoundingBox = TypedDict(
    'RouteSummaryBoundingBox',
    {
    'min_latitude': NotRequired["float"],
    'min_longitude': NotRequired["float"],
    'max_latitude': NotRequired["float"],
    'max_longitude': NotRequired["float"],
    },
)

RouteSummaryEndPoint = TypedDict(
    'RouteSummaryEndPoint',
    {
    'latitude': NotRequired["float"],
    'longitude': NotRequired["float"],
    },
)

RouteSummaryStartPoint = TypedDict(
    'RouteSummaryStartPoint',
    {
    'latitude': NotRequired["float"],
    'longitude': NotRequired["float"],
    },
)

RoutesGetCollectionResponse = TypedDict(
    'RoutesGetCollectionResponse',
    {
    'route_collection': NotRequired["RouteCollection"],
    'page': NotRequired["int"],
    'from': NotRequired["str"],
    },
)

RoutesGetGeometriesResponse = TypedDict(
    'RoutesGetGeometriesResponse',
    {
    'lines': NotRequired["dict[str, list[list[float]]]"],
    },
)

type RoutesGetLeaderboardAgeGroup = Literal['17-29', '30-39', '40-49', '50-59', '60+']

type RoutesGetLeaderboardCategory = Literal['MALE', 'FEMALE']

RoutesGetLeaderboardResponse = TypedDict(
    'RoutesGetLeaderboardResponse',
    {
    'results_data': NotRequired["Leaderboard"],
    'current_page': NotRequired["float"],
    },
)

RoutesGetMapResponse = TypedDict(
    'RoutesGetMapResponse',
    {
    'version': NotRequired["str"],
    'units': NotRequired["str"],
    'form_values': NotRequired["RoutesGetMapResponseFormValues"],
    'route_tags': NotRequired["list[Tag]"],
    'selected_users': NotRequired["list[Any]"],
    'routes_geo_json': NotRequired["RoutesGetMapResponseRoutesGeoJson"],
    'routes_geo_json_failed': NotRequired["bool"],
    'route_countries': NotRequired["list[str]"],
    'user_countries': NotRequired["list[str]"],
    'map_settings': NotRequired["RoutesGetMapResponseMapSettings"],
    },
)

RoutesGetMapResponseFormValues = TypedDict(
    'RoutesGetMapResponseFormValues',
    {
    'search_query': NotRequired["str"],
    'country': NotRequired["list[Any]"],
    'tag': NotRequired["list[str]"],
    'include_ridden_routes': NotRequired["bool"],
    'created_by': NotRequired["list[Any]"],
    },
)

RoutesGetMapResponseMapSettings = TypedDict(
    'RoutesGetMapResponseMapSettings',
    {
    'user_countries': NotRequired["bool"],
    'include_user_completion': NotRequired["bool"],
    },
)

RoutesGetMapResponseRoutesGeoJson = TypedDict(
    'RoutesGetMapResponseRoutesGeoJson',
    {
    'type': NotRequired["str"],
    'features': NotRequired["list[RoutesGetMapResponseRoutesGeoJsonFeaturesItem]"],
    },
)

RoutesGetMapResponseRoutesGeoJsonFeaturesItem = TypedDict(
    'RoutesGetMapResponseRoutesGeoJsonFeaturesItem',
    {
    'id': NotRequired["str"],
    'type': NotRequired["str"],
    'geometry': NotRequired["RoutesGetMapResponseRoutesGeoJsonFeaturesItemGeometry"],
    'properties': NotRequired["RoutesGetMapResponseRoutesGeoJsonFeaturesItemProperties"],
    },
)

RoutesGetMapResponseRoutesGeoJsonFeaturesItemGeometry = TypedDict(
    'RoutesGetMapResponseRoutesGeoJsonFeaturesItemGeometry',
    {
    'type': NotRequired["str"],
    'coordinates': NotRequired["list[float]"],
    },
)

RoutesGetMapResponseRoutesGeoJsonFeaturesItemProperties = TypedDict(
    'RoutesGetMapResponseRoutesGeoJsonFeaturesItemProperties',
    {
    'id': NotRequired["str"],
    'name': NotRequired["str"],
    'content_source': NotRequired["str"],
    'distance_meters': NotRequired["float"],
    'completed_distance_meters': NotRequired["float | None"],
    'completed': NotRequired["bool"],
    },
)

RoutesGetRouteFavoriteStateResponse = TypedDict(
    'RoutesGetRouteFavoriteStateResponse',
    {
    'contains_route': NotRequired["str"],
    'error': NotRequired["bool"],
    },
)

RoutesGetRouteResponse = TypedDict(
    'RoutesGetRouteResponse',
    {
    'route': NotRequired["RouteDetail"],
    'is_mobile': NotRequired["bool"],
    'similar_routes_promise': NotRequired["list[RouteSummary]"],
    'current_url': NotRequired["str"],
    'route_climbs_enabled': NotRequired["bool"],
    'segments': NotRequired["list[Segment]"],
    'delete_allowed': NotRequired["bool"],
    'ride_later_enabled': NotRequired["bool"],
    'planned_badge': NotRequired["Any"],
    },
)

RoutesGetRouteRiderDetailResponse = TypedDict(
    'RoutesGetRouteRiderDetailResponse',
    {
    'route': NotRequired["RouteSummary"],
    },
)

RoutesGetRouteSummaryResponse = TypedDict(
    'RoutesGetRouteSummaryResponse',
    {
    'route': NotRequired["RouteSummary"],
    },
)

RoutesGetRoutesHomeResponse = TypedDict(
    'RoutesGetRoutesHomeResponse',
    {
    'route_global_collections_promise': NotRequired["list[CollectionSummary]"],
    'route_collections_promise': NotRequired["list[CollectionSummary]"],
    'trending_routes_promise': NotRequired["list[RouteSummary]"],
    'collection_swimlane': NotRequired["RouteCollection"],
    'latest_official_routes_promise': NotRequired["list[RouteSummary]"],
    'recommended_routes_to_user': NotRequired["list[RouteSummary]"],
    'top_community_routes_promise': NotRequired["list[RouteSummary]"],
    'featured_route_creators_promise': NotRequired["list[RoutesGetRoutesHomeResponseFeaturedRouteCreatorsPromiseItem]"],
    },
)

RoutesGetRoutesHomeResponseFeaturedRouteCreatorsPromiseItem = TypedDict(
    'RoutesGetRoutesHomeResponseFeaturedRouteCreatorsPromiseItem',
    {
    'uid': NotRequired["str"],
    'username': NotRequired["str"],
    'routes_count': NotRequired["int"],
    'profile_picture_url': NotRequired["str"],
    },
)

type RoutesGetSegmentLeaderboardAgeGroup = Literal['17-29', '30-39', '40-49', '50-59', '60+']

RoutesGetSegmentLeaderboardResponse = TypedDict(
    'RoutesGetSegmentLeaderboardResponse',
    {
    'results_data': NotRequired["Leaderboard"],
    'current_page': NotRequired["float"],
    },
)

type RoutesGetSegmentLeaderboardSex = Literal['MALE', 'FEMALE']

RoutesImportRouteBody = TypedDict(
    'RoutesImportRouteBody',
    {
    'route_file': "FileContent",
    'route_name': "str",
    'elevation_snapping': NotRequired["bool"],
    },
)

RoutesListPassesResponse = TypedDict(
    'RoutesListPassesResponse',
    {
    'my_or_friend_passes_result': NotRequired["RoutesListPassesResponseMyOrFriendPassesResult"],
    'recent_passes_result': NotRequired["RoutesListPassesResponseRecentPassesResult"],
    'friends_ids': NotRequired["list[str]"],
    'current_page': NotRequired["float"],
    'selected_user': NotRequired["Any"],
    },
)

RoutesListPassesResponseMyOrFriendPassesResult = TypedDict(
    'RoutesListPassesResponseMyOrFriendPassesResult',
    {
    'total_count': NotRequired["int"],
    'passes': NotRequired["list[RoutePass]"],
    },
)

RoutesListPassesResponseRecentPassesResult = TypedDict(
    'RoutesListPassesResponseRecentPassesResult',
    {
    'total_count': NotRequired["int"],
    'passes': NotRequired["list[RoutePass]"],
    },
)

RoutesListSegmentPassesResponse = TypedDict(
    'RoutesListSegmentPassesResponse',
    {
    'results_data': NotRequired["RoutesListSegmentPassesResponseResultsData"],
    'current_page': NotRequired["float"],
    },
)

RoutesListSegmentPassesResponseResultsData = TypedDict(
    'RoutesListSegmentPassesResponseResultsData',
    {
    'total_count': NotRequired["int"],
    'passes': NotRequired["list[RoutePass]"],
    },
)

RoutesListSegmentsResponse = TypedDict(
    'RoutesListSegmentsResponse',
    {
    'initial_segment_id': NotRequired["Any"],
    'segments_with_leaderboards': NotRequired["list[SegmentLeaderboard]"],
    'uid': NotRequired["str"],
    },
)

type RoutesSearchRoutesOrderBy = Literal['ETA', 'DISTANCE', 'ELEVATION', 'RATING', 'NAME', 'ONLINE_RIDERS', 'CREATED_AT', 'PUBLISHED_AT']

type RoutesSearchRoutesOrderDir = Literal['ASC', 'DESC']

RoutesSearchRoutesResponse = TypedDict(
    'RoutesSearchRoutesResponse',
    {
    'routes': NotRequired["list[RouteSummary]"],
    'route_tags': NotRequired["list[Tag]"],
    'form_values': NotRequired["RoutesSearchRoutesResponseFormValues"],
    'route_collections': NotRequired["list[CollectionSummary]"],
    'should_show_routes': NotRequired["bool"],
    'units': NotRequired["str"],
    'editor_backlink': NotRequired["Any"],
    'selected_users': NotRequired["list[Any]"],
    'total_routes_count': NotRequired["int"],
    },
)

RoutesSearchRoutesResponseFormValues = TypedDict(
    'RoutesSearchRoutesResponseFormValues',
    {
    'search_query': NotRequired["str"],
    'country': NotRequired["list[str]"],
    'tag': NotRequired["list[Any]"],
    'include_ridden_routes': NotRequired["bool"],
    'created_by': NotRequired["list[Any]"],
    'offset': NotRequired["int"],
    'order_dir': NotRequired["str"],
    'order_by': NotRequired["str"],
    },
)

RoutesUpdateMapSettingsBody = TypedDict(
    'RoutesUpdateMapSettingsBody',
    {
    'user_countries': "bool",
    'include_user_completion': "bool",
    },
)

ScheduledEntry = TypedDict(
    'ScheduledEntry',
    {
    'id': NotRequired["str"],
    'name': NotRequired["str"],
    'type': NotRequired["str"],
    'datetime': NotRequired["str"],
    },
)

Segment = TypedDict(
    'Segment',
    {
    'id': NotRequired["str"],
    'name': NotRequired["str"],
    'type': NotRequired["str"],
    'start_point_distance_meters': NotRequired["float"],
    'end_point_distance_meters': NotRequired["float"],
    'distance_meters': NotRequired["float"],
    'elevation_meters': NotRequired["float"],
    'average_grade': NotRequired["float"],
    'climb_category': NotRequired["str | None"],
    'color': NotRequired["str"],
    },
)

SegmentLeaderboard = TypedDict(
    'SegmentLeaderboard',
    {
    'segment': NotRequired["Segment"],
    'friend_leaderboard': NotRequired["Leaderboard"],
    'user_passes': NotRequired["SegmentLeaderboardUserPasses"],
    },
)

SegmentLeaderboardUserPasses = TypedDict(
    'SegmentLeaderboardUserPasses',
    {
    'total_count': NotRequired["int"],
    'passes': NotRequired["list[RoutePass]"],
    },
)

Tag = TypedDict(
    'Tag',
    {
    'name': NotRequired["str"],
    'slug': NotRequired["str"],
    'tags': NotRequired["list[Tag]"],
    'is_new': NotRequired["bool"],
    'icon': NotRequired["Any"],
    },
)

TrainingInsight = TypedDict(
    'TrainingInsight',
    {
    'type': NotRequired["str"],
    'period': NotRequired["str"],
    'active': NotRequired["bool"],
    'target': NotRequired["float"],
    'value': NotRequired["float"],
    },
)

TrainingPlan = TypedDict(
    'TrainingPlan',
    {
    'id': NotRequired["str"],
    'name': NotRequired["str"],
    'description': NotRequired["str"],
    'background_image_url': NotRequired["str"],
    'card_image_url': NotRequired["str"],
    'card_image_url_featured': NotRequired["str"],
    'total_duration_seconds': NotRequired["float"],
    'expected_duration_days': NotRequired["float"],
    'coins_for_completion': NotRequired["int"],
    'blocks_count': NotRequired["int"],
    'training_units_count': NotRequired["int"],
    'tags': NotRequired["list[TrainingPlanTagsItem]"],
    },
)

TrainingPlanBlock = TypedDict(
    'TrainingPlanBlock',
    {
    'id': NotRequired["str"],
    'name': NotRequired["str"],
    'order': NotRequired["int"],
    'expected_duration_days': NotRequired["float"],
    'training_units': NotRequired["list[TrainingPlanBlockTrainingUnitsItem]"],
    },
)

TrainingPlanBlockTrainingUnitsItem = TypedDict(
    'TrainingPlanBlockTrainingUnitsItem',
    {
    'id': NotRequired["str"],
    'unit_id': NotRequired["str"],
    'duration_seconds': NotRequired["float"],
    'order': NotRequired["int"],
    'finished': NotRequired["bool"],
    'expected_block_day': NotRequired["float"],
    },
)

TrainingPlanTagsItem = TypedDict(
    'TrainingPlanTagsItem',
    {
    'id': NotRequired["str"],
    'name': NotRequired["str"],
    'color': NotRequired["str"],
    },
)

TrainingPlansGetRegistrationResponse = TypedDict(
    'TrainingPlansGetRegistrationResponse',
    {
    'joined': NotRequired["bool"],
    'error': NotRequired["Any"],
    },
)

TrainingPlansGetTrainingPlanResponse = TypedDict(
    'TrainingPlansGetTrainingPlanResponse',
    {
    'training_plan': NotRequired["TrainingPlan"],
    'blocks': NotRequired["list[TrainingPlanBlock]"],
    'first_block_workouts': NotRequired["list[WorkoutSummary]"],
    'rest_blocks_workouts': NotRequired["list[list[WorkoutSummary]]"],
    'next_workout_id': NotRequired["str"],
    'next_workout_route_id': NotRequired["str"],
    'joined': NotRequired["bool"],
    'done': NotRequired["bool"],
    },
)

TrainingPlansJoinTrainingPlanBody = TypedDict(
    'TrainingPlansJoinTrainingPlanBody',
    {
    'start_at': "str",
    },
)

TrainingPlansListTrainingPlansResponse = TypedDict(
    'TrainingPlansListTrainingPlansResponse',
    {
    'filter_options': NotRequired["TrainingPlansListTrainingPlansResponseFilterOptions"],
    'training_plans': NotRequired["list[TrainingPlan]"],
    },
)

TrainingPlansListTrainingPlansResponseFilterOptions = TypedDict(
    'TrainingPlansListTrainingPlansResponseFilterOptions',
    {
    'goals': NotRequired["list[Tag]"],
    'difficulties': NotRequired["list[Tag]"],
    },
)

Trophy = TypedDict(
    'Trophy',
    {
    'route_id': NotRequired["float"],
    'segment_id': NotRequired["str"],
    'activity_id': NotRequired["str"],
    'rewarded_at': NotRequired["str"],
    'rewarded_at_display': NotRequired["str"],
    'type': NotRequired["str"],
    'value': NotRequired["float"],
    'time_seconds': NotRequired["float"],
    'activity_overview': NotRequired["TrophyActivityOverview"],
    'segment': NotRequired["Segment"],
    },
)

TrophyActivityOverview = TypedDict(
    'TrophyActivityOverview',
    {
    'id': NotRequired["str"],
    'title': NotRequired["str"],
    },
)

WeekStats = TypedDict(
    'WeekStats',
    {
    'week_start': NotRequired["str"],
    'week_end': NotRequired["str"],
    'metrics': NotRequired["list[DisplayMetric]"],
    'activity_type_stats': NotRequired["WeekStatsActivityTypeStats"],
    },
)

WeekStatsActivityTypeStats = TypedDict(
    'WeekStatsActivityTypeStats',
    {
    'ride': NotRequired["WeekStatsActivityTypeStatsRide"],
    'workout': NotRequired["WeekStatsActivityTypeStatsWorkout"],
    'event': NotRequired["WeekStatsActivityTypeStatsEvent"],
    'outdoor': NotRequired["WeekStatsActivityTypeStatsOutdoor"],
    },
)

WeekStatsActivityTypeStatsEvent = TypedDict(
    'WeekStatsActivityTypeStatsEvent',
    {
    'dist_m': NotRequired["float"],
    'elev_m': NotRequired["float"],
    'k_cal': NotRequired["float"],
    'moving_time_sec': NotRequired["float"],
    'if': NotRequired["float"],
    'training_score': NotRequired["float"],
    'activity_count': NotRequired["int"],
    },
)

WeekStatsActivityTypeStatsOutdoor = TypedDict(
    'WeekStatsActivityTypeStatsOutdoor',
    {
    'dist_m': NotRequired["float"],
    'elev_m': NotRequired["float"],
    'k_cal': NotRequired["float"],
    'moving_time_sec': NotRequired["float"],
    'if': NotRequired["float"],
    'training_score': NotRequired["float"],
    'activity_count': NotRequired["int"],
    },
)

WeekStatsActivityTypeStatsRide = TypedDict(
    'WeekStatsActivityTypeStatsRide',
    {
    'dist_m': NotRequired["float"],
    'elev_m': NotRequired["float"],
    'k_cal': NotRequired["float"],
    'moving_time_sec': NotRequired["float"],
    'if': NotRequired["float"],
    'training_score': NotRequired["float"],
    'activity_count': NotRequired["int"],
    },
)

WeekStatsActivityTypeStatsWorkout = TypedDict(
    'WeekStatsActivityTypeStatsWorkout',
    {
    'dist_m': NotRequired["float"],
    'elev_m': NotRequired["float"],
    'k_cal': NotRequired["float"],
    'moving_time_sec': NotRequired["float"],
    'if': NotRequired["float"],
    'training_score': NotRequired["float"],
    'activity_count': NotRequired["int"],
    },
)

WorkoutCollection = TypedDict(
    'WorkoutCollection',
    {
    'slug': NotRequired["str"],
    'name': NotRequired["str"],
    'description': NotRequired["str"],
    'collection_type': NotRequired["str"],
    'is_editable': NotRequired["bool"],
    'items_count': NotRequired["int"],
    'picture_url': NotRequired["str"],
    'workouts': NotRequired["list[WorkoutSummary]"],
    },
)

WorkoutDetail = TypedDict(
    'WorkoutDetail',
    {
    'id': NotRequired["str"],
    'name': NotRequired["str"],
    'tss': NotRequired["float"],
    'rtl': NotRequired["float"],
    'coins_for_completion': NotRequired["int"],
    'duration': NotRequired["float"],
    'training_effects': NotRequired["list[str]"],
    'difficulty': NotRequired["str"],
    'segments': NotRequired["list[WorkoutInterval]"],
    'user_metrics': NotRequired["WorkoutMetrics"],
    'recommended_route': NotRequired["RecommendedRoute"],
    'segment_type': NotRequired["str"],
    'branding_images': NotRequired["list[str]"],
    'created_by': NotRequired["WorkoutDetailCreatedBy"],
    'if': NotRequired["float"],
    'description': NotRequired["str"],
    'access': NotRequired["str"],
    'instructions': NotRequired["list[WorkoutDetailInstructionsItem]"],
    'collection': NotRequired["list[str]"],
    'route_can_be_changed': NotRequired["bool"],
    'is_custom_plan_workout': NotRequired["bool"],
    },
)

WorkoutDetailCreatedBy = TypedDict(
    'WorkoutDetailCreatedBy',
    {
    'firebase_uid': NotRequired["str"],
    'username': NotRequired["str"],
    },
)

WorkoutDetailInstructionsItem = TypedDict(
    'WorkoutDetailInstructionsItem',
    {
    'text': NotRequired["str"],
    'show_duration': NotRequired["float"],
    'duration_from_start': NotRequired["float"],
    },
)

WorkoutInstruction = TypedDict(
    'WorkoutInstruction',
    {
    'text': "str",
    'show_duration': "int",
    'duration_from_start': "int",
    },
)

WorkoutInterval = TypedDict(
    'WorkoutInterval',
    {
    'duration': NotRequired["float"],
    'interval_type': NotRequired["str"],
    'type': NotRequired["str"],
    'value_start': NotRequired["float"],
    'value_end': NotRequired["float"],
    'secondary_type': NotRequired["str | None"],
    'secondary_min': NotRequired["float | None"],
    'secondary_max': NotRequired["float | None"],
    },
)

WorkoutMetrics = TypedDict(
    'WorkoutMetrics',
    {
    'user_ftp': NotRequired["float"],
    'user_ftp_source': NotRequired["str"],
    'user_weight': NotRequired["float"],
    'user_max_hr': NotRequired["float"],
    'estimate_max_hr': NotRequired["float"],
    'power_zones': NotRequired["list[float]"],
    'default_power_zones': NotRequired["list[float]"],
    'heart_rate_zones': NotRequired["list[float]"],
    'default_heart_rate_zones': NotRequired["list[float]"],
    },
)

WorkoutSegmentInput = TypedDict(
    'WorkoutSegmentInput',
    {
    'duration': "int",
    'interval_type': "WorkoutSegmentInputIntervalType",
    'primary_type': "WorkoutSegmentInputPrimaryType",
    'primary_start': NotRequired["float"],
    'primary_end': NotRequired["float"],
    'secondary_min': NotRequired["float"],
    'secondary_max': NotRequired["float"],
    'secondary_type': NotRequired["WorkoutSegmentInputSecondaryType"],
    },
)

type WorkoutSegmentInputIntervalType = Literal['CONSTANT', 'FREE_RIDE', 'RAMP']

type WorkoutSegmentInputPrimaryType = Literal['FTP', 'POWER', 'WKG']

type WorkoutSegmentInputSecondaryType = Literal['CADENCE']

WorkoutSummary = TypedDict(
    'WorkoutSummary',
    {
    'id': NotRequired["str"],
    'name': NotRequired["str"],
    'tss': NotRequired["float"],
    'rtl': NotRequired["float"],
    'coins_for_completion': NotRequired["int"],
    'duration': NotRequired["float"],
    'training_effects': NotRequired["list[str]"],
    'difficulty': NotRequired["str"],
    'segments': NotRequired["list[WorkoutInterval]"],
    'user_metrics': NotRequired["WorkoutMetrics"],
    'recommended_route': NotRequired["RecommendedRoute"],
    'segment_type': NotRequired["str"],
    'branding_images': NotRequired["list[str]"],
    'completed': NotRequired["bool"],
    },
)

WorkoutsCreateWorkoutBody = TypedDict(
    'WorkoutsCreateWorkoutBody',
    {
    'name': "str",
    'description': NotRequired["str"],
    'tags': NotRequired["list[str]"],
    'access': "WorkoutsCreateWorkoutBodyAccess",
    'recommended_route_id': "str",
    'segments': "list[WorkoutSegmentInput]",
    'instructions': NotRequired["list[WorkoutInstruction]"],
    },
)

type WorkoutsCreateWorkoutBodyAccess = Literal['PUBLIC', 'PRIVATE', 'UNLISTED']

type WorkoutsGetCollectionOrderBy = Literal['DURATION', 'DIFFICULTY', 'LATEST']

type WorkoutsGetCollectionOrderDir = Literal['ASC', 'DESC']

WorkoutsGetCollectionResponse = TypedDict(
    'WorkoutsGetCollectionResponse',
    {
    'collection': NotRequired["WorkoutCollection"],
    'sorting_criteria': NotRequired["WorkoutsGetCollectionResponseSortingCriteria"],
    },
)

WorkoutsGetCollectionResponseSortingCriteria = TypedDict(
    'WorkoutsGetCollectionResponseSortingCriteria',
    {
    'order_by': NotRequired["str"],
    'order_dir': NotRequired["str"],
    },
)

WorkoutsGetWorkoutFavoriteStateResponse = TypedDict(
    'WorkoutsGetWorkoutFavoriteStateResponse',
    {
    'contains_workout': NotRequired["str"],
    'error': NotRequired["bool"],
    },
)

WorkoutsGetWorkoutOptionsResponse = TypedDict(
    'WorkoutsGetWorkoutOptionsResponse',
    {
    'training_effects_tags': NotRequired["Tag"],
    'route': NotRequired["WorkoutsGetWorkoutOptionsResponseRoute"],
    'user_ftp': NotRequired["float"],
    'user_weight': NotRequired["float"],
    'user_power_zones': NotRequired["ZoneLimits"],
    'show_tutorial': NotRequired["bool"],
    },
)

WorkoutsGetWorkoutOptionsResponseRoute = TypedDict(
    'WorkoutsGetWorkoutOptionsResponseRoute',
    {
    'id': NotRequired["str"],
    'name': NotRequired["str"],
    'bg_image': NotRequired["str"],
    },
)

WorkoutsGetWorkoutResponse = TypedDict(
    'WorkoutsGetWorkoutResponse',
    {
    'current_url': NotRequired["str"],
    'workout': NotRequired["WorkoutDetail"],
    'workout_ftp': NotRequired["WorkoutsGetWorkoutResponseWorkoutFtp"],
    'workout_wap': NotRequired["float"],
    'similar_workouts': NotRequired["list[WorkoutSummary]"],
    'uid': NotRequired["str"],
    'can_edit': NotRequired["bool"],
    'planned_badge': NotRequired["Any"],
    },
)

WorkoutsGetWorkoutResponseWorkoutFtp = TypedDict(
    'WorkoutsGetWorkoutResponseWorkoutFtp',
    {
    'min': NotRequired["float"],
    'max': NotRequired["float"],
    },
)

WorkoutsGetWorkoutRiderDetailResponse = TypedDict(
    'WorkoutsGetWorkoutRiderDetailResponse',
    {
    'workout': NotRequired["WorkoutSummary"],
    },
)

WorkoutsGetWorkoutsHomeResponse = TypedDict(
    'WorkoutsGetWorkoutsHomeResponse',
    {
    'featured_workouts': NotRequired["list[Any]"],
    'global_collections': NotRequired["list[ProviderCollection]"],
    'collection_swimlane': NotRequired["WorkoutCollection"],
    'recommended_collection': NotRequired["WorkoutCollection"],
    'my_collections': NotRequired["list[ProviderCollection]"],
    'latest_workouts': NotRequired["list[WorkoutSummary]"],
    'training_plans': NotRequired["list[TrainingPlan]"],
    'create_workout_link': NotRequired["str"],
    },
)

WorkoutsImportWorkoutBody = TypedDict(
    'WorkoutsImportWorkoutBody',
    {
    'file': "FileContent",
    },
)

WorkoutsSearchWorkoutsResponse = TypedDict(
    'WorkoutsSearchWorkoutsResponse',
    {
    'workout_tags': NotRequired["list[Tag]"],
    'form_values': NotRequired["WorkoutsSearchWorkoutsResponseFormValues"],
    'workouts': NotRequired["list[WorkoutSummary]"],
    'collections': NotRequired["list[CollectionSummary]"],
    'should_show_workouts': NotRequired["bool"],
    'has_more': NotRequired["bool"],
    },
)

WorkoutsSearchWorkoutsResponseFormValues = TypedDict(
    'WorkoutsSearchWorkoutsResponseFormValues',
    {
    'search_query': NotRequired["str"],
    'workout_tags': NotRequired["list[Any]"],
    },
)

WorkoutsUpdateWorkoutBody = TypedDict(
    'WorkoutsUpdateWorkoutBody',
    {
    'name': "str",
    'description': NotRequired["str"],
    'tags': NotRequired["list[str]"],
    'access': "WorkoutsUpdateWorkoutBodyAccess",
    'recommended_route_id': "str",
    'segments': "list[WorkoutSegmentInput]",
    'instructions': NotRequired["list[WorkoutInstruction]"],
    },
)

type WorkoutsUpdateWorkoutBodyAccess = Literal['PUBLIC', 'PRIVATE', 'UNLISTED']

ZoneLimits = TypedDict(
    'ZoneLimits',
    {
    'threshold_1': NotRequired["float"],
    'threshold_2': NotRequired["float"],
    'threshold_3': NotRequired["float"],
    'threshold_4': NotRequired["float"],
    'threshold_5': NotRequired["float"],
    'threshold_6': NotRequired["float"],
    },
)

ZoneSettings = TypedDict(
    'ZoneSettings',
    {
    'type': NotRequired["str"],
    'value': NotRequired["float"],
    'estimate_value': NotRequired["float"],
    'unit': NotRequired["str"],
    'max_value': NotRequired["float"],
    'max_percentage': NotRequired["float"],
    'zones': NotRequired["list[ZoneSettingsZonesItem]"],
    'title': NotRequired["str"],
    'description': NotRequired["str"],
    'tooltip': NotRequired["str"],
    'settings_label': NotRequired["str"],
    'default_zones': NotRequired["list[ZoneSettingsDefaultZonesItem]"],
    },
)

ZoneSettingsDefaultZonesItem = TypedDict(
    'ZoneSettingsDefaultZonesItem',
    {
    'color': NotRequired["str"],
    'value': NotRequired["float"],
    },
)

ZoneSettingsZonesItem = TypedDict(
    'ZoneSettingsZonesItem',
    {
    'color': NotRequired["str"],
    'value': NotRequired["float"],
    },
)
