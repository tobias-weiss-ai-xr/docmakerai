import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';

const sidebars: SidebarsConfig = {
  tutorialSidebar: [
    'index',
    {
      type: 'category',
      label: '💬 Team Chat (openSME)',
      collapsed: false,
      items: ['chat-tuwunel'],
    },
    {
      type: 'category',
      label: '🚀 Quick Start',
      collapsed: false,
      items: [
        'sogo-login',
        'sogo-logout',
      ],
    },
    {
      type: 'category',
      label: '📧 Daily Workflows',
      collapsed: false,
      items: [
        'sogo-calendar-create-event',
        'sogo-calendar-recurring',
        'sogo-calendar-edit-delete',
        'sogo-mail-read',
        'sogo-mail-reply-forward-delete',
        'sogo-calendar-freebusy',
      ],
    },
    {
      type: 'category',
      label: '📅 Calendar Management',
      items: [
        'sogo-calendar-views',
        'sogo-calendar-share',
        'sogo-calendar-subscribe',
        'sogo-calendar-ical',
      ],
    },
    {
      type: 'category',
      label: '📨 Mail Organization',
      items: [
        'sogo-mail-folder-management',
        'sogo-mail-folders-filters',
        'sogo-mail-signatures',
        'sogo-mail-compose',
      ],
    },
    {
      type: 'category',
      label: '👥 Contacts Management',
      items: [
        'sogo-contacts-add',
        'sogo-contacts-edit-delete',
        'sogo-contacts-import-export',
      ],
    },
    {
      type: 'category',
      label: '⚙️ Account Settings',
      items: [
        'sogo-preferences',
        'sogo-password-change',
        'sogo-vacation',
      ],
    },
    {
      type: 'category',
      label: '🔧 Advanced Features',
      items: [
        'sogo-delegation',
        'sogo-tasks',
        'sogo-resource-booking',
        'sogo-global-search',
      ],
    },
    {
      type: 'category',
      label: '📊 Meta',
      items: [
        'performance',
        'roadmap',
      ],
    },
  ],
};

export default sidebars;
