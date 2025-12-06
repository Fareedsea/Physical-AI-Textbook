import React from 'react';
import OriginalLayout from '@theme-original/Layout';
import RAGChat from '../../components/RAGChat';
import SelectToQuestion from '../../components/SelectToQuestion';

function Layout(props) {
  const handleTextSelected = (selectedText, context) => {
    // This would ideally open the chat and pre-fill with selected text
    console.log('Selected text:', selectedText);
  };

  return (
    <>
      <OriginalLayout {...props}>
        {props.children}
        <SelectToQuestion onTextSelected={handleTextSelected} />
        <RAGChat />
      </OriginalLayout>
    </>
  );
}

export default Layout;