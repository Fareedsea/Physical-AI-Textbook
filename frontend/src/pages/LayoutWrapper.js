import React from 'react';
import Layout from '@theme/Layout';
import RAGChat from '../components/RAGChat';
import SelectToQuestion from '../components/SelectToQuestion';

const LayoutWrapper = (props) => {
  const handleTextSelected = (selectedText, context) => {
    // This would ideally open the chat and pre-fill with selected text
    console.log('Selected text:', selectedText);
  };

  return (
    <Layout {...props}>
      {props.children}
      <SelectToQuestion onTextSelected={handleTextSelected} />
      <RAGChat />
    </Layout>
  );
};

export default LayoutWrapper;