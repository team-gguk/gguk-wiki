# 용어집

직역으로 코드에서 찾을 수 없는 기획 용어만 적는다. 기획 용어 가나다순으로 넣고, 경로는 적지 않고 심볼명만 적는다. 규칙은 [procedures/ingest.md](../procedures/ingest.md#용어집-반영)를 따른다.

| 기획 용어 | 동의어 | Node | Android | iOS |
| --- | --- | --- | --- | --- |
| 가까운순 | 거리순 | `nearby`, `distance` | `NEAREST`, `NEARBY` | `nearby`, `distance` |
| 경과일 초기화 확인 | Access | `recordAccess` | `recordPinAccess` | `RecordPinAccessUseCase` |
| 공동방 | | `shared` | `GROUP` | `shared` |
| 공동방 생성 유도 | Nudge | | `RoomNudgeSheet` | `RoomCreationPromptView` |
| 꾹 Pick | | `ggukPick` | `GGUK_PICK` | `recommended` |
| 대표 캐릭터 | | | `RoomCharacter` | `HomeMascotView` |
| 둘러보기 | | `guest` | | `tapBrowse` |
| 등록자 | | `createdBy` | `Registrant` | `createdBy` |
| 마이페이지 | | | `MyPageGraph` | `ProfileTabView` |
| 마지막 로그인 수단 해제 제한 | | `LAST_IDENTITY` | | `lastIdentity` |
| 목록 정렬 기준 | | `PinSortOption` | `MapMarkerSortOption` | `PinSort` |
| 방 선택 시트 | | | `RoomPickerSheet` | `SavePostSheet` |
| 3단 바텀시트 | | | `BottomSheetLevel` | `MHBottomSheetDetent` |
| 소셜 로그인 수단 연결 | | `IdentityService` | | `LinkIdentityUseCase` |
| 알림함 | | `notifications` | `NotificationGraph` | `NotificationTabView` |
| 외부 공유 수신 | | | `ShareReceiverActivity` | `ShareViewController` |
| 원문 링크 | | `originalUrl` | `sourceUrl` | `sourceURL` |
| 장소 | 핀 | `pins` | `Place` | `Pin` |
| 장소분류 라벨 | | `LabelGroup` | `PlaceLabel` | `PinCategory` |
| 저장 탭 | 방 리스트 탭 | | `RoomGraph` | `ArchiveTabView` |
| 지도 핀 묶음 | 클러스터 | | `RoomMapClusterPin` | `clusterMarker` |
| 카드 열람 확인 | Consumed | | `SwipeForward` | `swipeForward` |
| 카테고리 필터 | | `PinCategoryOption` | `PlaceCategoryFilter` | `PlaceCategoryFilter` |
| 커스텀 핀 마커 | | | `RoomMapPin` | `MapMarker` |
| 홈 정렬 기준 | | `SortOption` | `DeckSort` | `PinFilter` |
| 홈 카드 자동 전환 | | | `ResolveNextDeckUseCase` | `nextProbeTarget` |
