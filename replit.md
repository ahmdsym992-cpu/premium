# Overview

This is a Telegram bot application built using the Telethon library. The bot serves as a points-based reward system where users can complete tasks (surveys, app installations, watching ads) to earn points and eventually redeem them for Telegram Premium. The application is designed to run 24/7 and uses a simple JSON file-based storage system for user points tracking.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Bot Framework
- **Technology**: Telethon (Python Telegram bot library)
- **Rationale**: Telethon provides MTProto API access for comprehensive Telegram bot functionality
- **Key Features**: Event-driven architecture for handling user interactions, inline buttons for navigation

## Authentication & Configuration
- **Environment Variables**: API credentials (API_ID, API_HASH, BOT_TOKEN) are loaded from environment variables
- **Rationale**: Separates sensitive credentials from code, enables deployment flexibility
- **Security**: Credentials should never be hardcoded in production

## Data Storage
- **Solution**: JSON file-based storage (`users_points.json`)
- **Structure**: Simple key-value mapping of user IDs to point balances
- **Rationale**: Lightweight solution for prototype/small-scale deployment
- **Limitations**: Not suitable for high-concurrency or large-scale production use
- **Considerations**: May need migration to proper database (PostgreSQL, MongoDB) for scalability

## Task Management System
- **Design**: Hardcoded task list with predefined point rewards
- **Task Types**: 
  - Surveys (800 points)
  - App installations (2000 points)
  - Ad viewing (400 points)
- **Structure**: Each task contains name, points value, and external URL
- **Rationale**: Simple approach for MVP; tasks can be externalized to database later

## Bot Interaction Flow
- **Welcome Message**: Displays current point balance and available actions
- **Event Handlers**: Uses Telethon's event decorators for command routing
- **User Experience**: Button-based navigation for task selection and completion

## Session Management
- **Session File**: `premium_farm` session file stores Telegram connection state
- **Persistence**: Maintains bot connection across restarts
- **Rationale**: Reduces re-authentication overhead

# External Dependencies

## Telegram API
- **Service**: Telegram Bot API via Telethon MTProto
- **Purpose**: Core bot functionality, message sending/receiving, user interaction
- **Credentials Required**: API_ID and API_HASH from my.telegram.org, BOT_TOKEN from @BotFather

## Third-Party Task Providers
- **Google Surveys**: Survey completion tasks
- **Google Play Store**: App installation tasks  
- **Ad Networks**: Video/banner ad viewing tasks
- **Integration Method**: External URLs for task completion verification

## Python Libraries
- **telethon**: Telegram MTProto client library
- **asyncio**: Asynchronous I/O for non-blocking operations
- **json**: Local data persistence
- **requests**: HTTP client for potential webhook/API integrations
- **logging**: Application logging and debugging

## Infrastructure Assumptions
- **Runtime**: Python 3.7+ environment
- **File System**: Write access for JSON storage and session files
- **Network**: Stable internet connection for Telegram API communication
- **Process Management**: Designed for continuous execution (24/7 uptime)