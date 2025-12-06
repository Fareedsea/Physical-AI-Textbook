import React, { useEffect } from 'react';
import { createSelectionMenu, getTextSelection, clearTextSelection } from '../utils/textSelection';

const SelectToQuestion = ({ onTextSelected }) => {
  useEffect(() => {
    const handleSelection = () => {
      const selection = getTextSelection();
      if (selection && selection.text.length > 0) {
        // Show a small menu to ask AI about the selected text
        createSelectionMenu(selection, (selectedText) => {
          if (onTextSelected) {
            onTextSelected(selectedText.text, selectedText.context);
          }
        });
      }
    };

    // Add event listener for text selection
    document.addEventListener('mouseup', handleSelection);

    // Cleanup
    return () => {
      document.removeEventListener('mouseup', handleSelection);
    };
  }, [onTextSelected]);

  return null; // This component doesn't render anything itself
};

export default SelectToQuestion;