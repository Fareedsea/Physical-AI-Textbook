/**
 * Utility functions for text selection handling
 */

export const getTextSelection = () => {
  const selection = window.getSelection();
  if (selection.rangeCount > 0) {
    const range = selection.getRangeAt(0);
    const selectedText = selection.toString().trim();

    if (selectedText) {
      // Get the surrounding context
      const startContainer = range.startContainer;
      const endContainer = range.endContainer;

      // Try to get more context around the selection
      let context = '';
      if (startContainer.nodeType === Node.ELEMENT_NODE) {
        context = startContainer.textContent || '';
      } else if (startContainer.parentNode) {
        context = startContainer.parentNode.textContent || '';
      }

      // Limit context length
      if (context.length > 500) {
        context = context.substring(0, 500) + '...';
      }

      return {
        text: selectedText,
        context: context,
        range: range
      };
    }
  }
  return null;
};

export const clearTextSelection = () => {
  if (window.getSelection) {
    window.getSelection().removeAllRanges();
  } else if (document.selection) {
    document.selection.empty();
  }
};

export const addTextSelectionListener = (callback) => {
  const handleMouseUp = () => {
    const selection = getTextSelection();
    if (selection) {
      callback(selection);
    }
  };

  document.addEventListener('mouseup', handleMouseUp);

  // Return a function to remove the listener
  return () => {
    document.removeEventListener('mouseup', handleMouseUp);
  };
};

export const createSelectionMenu = (selectedText, onAskAI) => {
  // Create a custom menu for the selected text
  const menu = document.createElement('div');
  menu.style.position = 'fixed';
  menu.style.zIndex = '10000';
  menu.style.backgroundColor = '#2e8555';
  menu.style.color = 'white';
  menu.style.padding = '5px 10px';
  menu.style.borderRadius = '4px';
  menu.style.cursor = 'pointer';
  menu.style.fontSize = '14px';
  menu.style.boxShadow = '0 2px 4px rgba(0,0,0,0.2)';

  menu.textContent = 'Ask AI';
  menu.onclick = () => {
    onAskAI(selectedText.text);
    document.body.removeChild(menu);
  };

  document.body.appendChild(menu);

  // Position the menu near the selection
  const selection = window.getSelection();
  if (selection.rangeCount > 0) {
    const range = selection.getRangeAt(0);
    const rect = range.getBoundingClientRect();
    menu.style.top = (rect.top - 30) + 'px';
    menu.style.left = (rect.left) + 'px';
  }

  // Remove menu after a delay
  setTimeout(() => {
    if (menu.parentNode) {
      document.body.removeChild(menu);
    }
  }, 3000);
};